#!/usr/bin/env python3
"""Helpers for the Libre DevOps Packer images.

Every pinned input lives in versions.yml (the build's own tools),
images/<name>/image.yml (ISO, hardening role, audit content) or tools/tools.yml
(what role images install), every hardening setting in
images/<name>/hardening/, and every CIS control an image does not meet in the
exception registry, exceptions.yml. This script is the only reader of those
files, so the justfile, the build and test scripts and CI always agree on them.

A golden image installs from an ISO and hardens itself. A role image names a
golden image as its `base`, starts from its finished disk, and adds tools: it
takes its hardening role, audit content, profile and exceptions from the base,
and can add exceptions of its own.

Usage: uv run scripts/images.py <command> [arguments]. Run with --help for the
commands. EXCEPTIONS_TODAY=YYYY-MM-DD makes the registry checks run as if on
that date, to see what will be due for review.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "images"
CACHE = ROOT / ".cache"
OUTPUT = ROOT / "output"
REGISTRY = ROOT / "exceptions.yml"
CATALOGUE = ROOT / "tools" / "tools.yml"
LOCKS = ROOT / "tools" / "locks"

# The Azure target (docs/azure.md). Each run makes its own gallery, so every image version in it is
# the first, and the gallery stage's outputs (`terraform output -json`) tell the builds where to
# publish.
AZURE_TARGET = "azure-arm"
AZURE_SETTINGS_FILE = ROOT / "azure.yml"
AZURE_GALLERY_FILE = OUTPUT / "azure" / "gallery.json"
AZURE_SETTINGS = ("location", "location_short", "name_prefix", "publisher", "gallery_sharing", "security_type", "build_vm_size", "smoke_vm_size", "os_disk_size_gb", "tags")

# How the tools in the catalogue install, each an Ansible task file in
# ansible/tools/, and the OS families a package tool must name packages for.
METHODS = ("package", "archive", "binary", "python", "tenv", "psmodule", "directory", "role")
# Methods whose download is pinned by its SHA-256 in tools/tools.yml.
SHA256_METHODS = ("archive", "binary", "psmodule")
FAMILIES = ("Debian", "RedHat")

# The exception registry's rules. An exception is decided for at most a year
# at a time, and warns a month before its review is due.
EXCEPTION_ID = re.compile(r"EX-\d{3}")
KINDS = ("deviation", "manual", "false-positive")
RISKS = ("low", "medium", "high")
STATUSES = ("active", "retired")
MAX_REVIEW_DAYS = 366
REVIEW_WARNING_DAYS = 30

# Lockdown role variables that switch one CIS control, or a whole section, on
# and off, such as rhel9cis_rule_1_4_1 and rhel9cis_section5.
RULE_VAR = re.compile(r"^[a-z0-9]+_rule_(\d+(?:_\d+)+)$")
SECTION_VAR = re.compile(r"^[a-z0-9]+_section\d+(?:_\d+)*$")
CONTROL = re.compile(r"\d+(?:\.\d+)+")

# HashiCorp's release signing key, bundled in keys/hashicorp.asc. Packer
# checksum files must carry a valid signature from it. Published at
# https://www.hashicorp.com/trust/security.
HASHICORP_FINGERPRINT = "C874011F0AB405110D02105534365D9472D7468F"

# PowerShell modules come from the PowerShell Gallery's v2 API, which serves
# each version's package and lists its hash.
PSGALLERY = "https://www.powershellgallery.com/api/v2"


class Failure(Exception):
    """A problem to report to the user without a traceback."""


# Loading


def load_yaml(path: Path) -> dict:
    try:
        with path.open(encoding="utf-8") as handle:
            data = yaml.safe_load(handle)
    except FileNotFoundError:
        raise Failure(f"{path.relative_to(ROOT)} does not exist") from None
    if not isinstance(data, dict):
        raise Failure(f"{path.relative_to(ROOT)} is not a YAML mapping")
    return data


def image_names() -> list[str]:
    return sorted(p.parent.name for p in IMAGES.glob("*/image.yml"))


@dataclass
class Image:
    name: str
    path: Path
    spec: dict

    @classmethod
    def load(cls, name: str) -> Image:
        path = IMAGES / name
        if not (path / "image.yml").is_file():
            known = ", ".join(image_names()) or "none"
            raise Failure(f"no image called {name!r} (known: {known})")
        return cls(name, path, load_yaml(path / "image.yml"))

    @property
    def base(self) -> Image | None:
        """The golden image a role image is built from; None for a golden image."""
        name = self.spec.get("base")
        return Image.load(str(name)) if name else None

    @property
    def golden(self) -> Image:
        """The image that carries the hardening: this one, or a role image's base."""
        return self.base or self

    @property
    def lineage(self) -> list[str]:
        """The names whose exceptions apply to this image: its own, then its base's."""
        base = self.base
        return [self.name, base.name] if base else [self.name]

    @property
    def role(self) -> dict:
        return self.golden.spec["hardening"]["role"]

    @property
    def audit(self) -> dict:
        return self.golden.spec["hardening"]["audit"]

    @property
    def role_name(self) -> str:
        return repo_name(self.role["repo"])

    @property
    def audit_name(self) -> str:
        return repo_name(self.audit["repo"])

    @property
    def role_dir(self) -> Path:
        return CACHE / "roles" / self.role_name

    @property
    def audit_archive(self) -> Path:
        return CACHE / "audit" / f"{self.audit_name}-{self.audit['commit']}.tar.gz"

    def targets(self) -> list[str]:
        """Source types declared in the Packer templates, such as qemu."""
        found = set()
        for template in self.path.glob("*.pkr.hcl"):
            found.update(re.findall(r'^source\s+"([\w-]+)"', template.read_text(), re.MULTILINE))
        return sorted(found)


def repo_name(url: str) -> str:
    return url.rstrip("/").removesuffix(".git").rsplit("/", 1)[-1]


# Hardening profile


def squash(text: object) -> str:
    """Folded YAML text as one line."""
    return " ".join(str(text or "").split())


@dataclass
class Setting:
    var: str
    value: object
    reason: str
    source: str
    exception: str = ""

    @property
    def disabled_control(self) -> str | None:
        """The CIS control this setting switches off, if it switches one off."""
        match = RULE_VAR.match(self.var)
        return match.group(1).replace("_", ".") if match and self.value is False else None


@dataclass
class Profile:
    """How an image applies its lockdown role on one target."""

    tag: str
    settings: list[Setting]
    # Filesystem kernel modules left loadable, when the harden step blocks the
    # rest; and the exception that records them.
    keep_modules: list[str] | None = None
    keep_modules_exception: str = ""
    # Services the default firewall zone allows, when the harden step sets them.
    firewall_services: list[str] | None = None

    def disabled_controls(self) -> set[str]:
        return {c for c in (s.disabled_control for s in self.settings) if c}


def load_profile(image: Image, target: str) -> Profile:
    """The CIS profile tag and the merged settings for one target. A role image has its base's."""
    image = image.golden
    hardening = image.path / "hardening"
    common = load_yaml(hardening / "common.yml")
    target_file = hardening / f"{target}.yml"
    if not target_file.is_file():
        raise Failure(f"{target_file.relative_to(ROOT)} does not exist: every target needs its own hardening file, even if empty")
    overlay = load_yaml(target_file)

    tag = overlay.get("profile", common.get("profile"))
    if not tag:
        raise Failure(f"{image.name}: no profile in hardening/common.yml")

    merged: dict[str, Setting] = {}
    for source, data in (("common.yml", common), (target_file.name, overlay)):
        for entry in data.get("settings") or []:
            merged[entry["var"]] = Setting(entry["var"], entry["value"], squash(entry.get("reason")), source, str(entry.get("exception") or ""))
    modules = overlay.get("filesystem_modules", common.get("filesystem_modules")) or {}
    services = overlay.get("firewall_services", common.get("firewall_services"))
    return Profile(
        tag,
        list(merged.values()),
        [str(m) for m in modules["keep"]] if "keep" in modules else None,
        str(modules.get("exception") or ""),
        [str(s) for s in services] if isinstance(services, list) else None,
    )


def role_defaults(image: Image) -> set[str]:
    if not image.role_dir.is_dir():
        raise Failure(f"{image.role_name} is not fetched: run `just deps {image.name}` first")
    names: set[str] = set()
    defaults = image.role_dir / "defaults"
    for path in sorted([defaults / "main.yml", *defaults.glob("main/*.yml")]):
        if path.is_file():
            names.update((yaml.safe_load(path.read_text(encoding="utf-8")) or {}).keys())
    return names


def role_controls(image: Image) -> set[str]:
    """The CIS controls the pinned role implements, from its rule variables."""
    return {m.group(1).replace("_", ".") for m in map(RULE_VAR.match, role_defaults(image)) if m}


# The exception registry


@dataclass
class Entry:
    """One decision in exceptions.yml: CIS controls an image does not meet."""

    id: str
    title: str
    kind: str
    risk: str
    status: str
    # "<image>" or "<image>/<target>" to the controls it covers there.
    controls: dict[str, list[str]]
    reason: str
    mitigation: str
    decided_by: str
    decided_on: date | None
    review_by: date | None
    findings: dict | None
    raw: dict = field(repr=False)

    @property
    def active(self) -> bool:
        return self.status == "active"

    def covers(self, image: str, target: str | None = None) -> list[str]:
        """The controls this entry covers for an image, or one of its targets."""
        found = list(self.controls.get(image, []))
        for key, controls in self.controls.items():
            if key.startswith(f"{image}/") and (target is None or key == f"{image}/{target}"):
                found += controls
        return found


def image_covers(entry: Entry, image: Image, target: str | None = None) -> list[str]:
    """The controls an entry covers for an image: its own, and for a role image its base's too."""
    found: list[str] = []
    for name in image.lineage:
        found += [c for c in entry.covers(name, target) if c not in found]
    return found


def allowed_findings(entry: Entry, names: list[str], target: str | None = None) -> list[str] | None:
    """The findings an entry accepts for an image (by its lineage): one list for all, or a list per
    image, where `<image>/<target>` comes before `<image>`, as with the controls."""
    if not isinstance(entry.findings, dict):
        return None
    allowed = entry.findings.get("allowed")
    if isinstance(allowed, dict):
        keys = [key for name in names for key in ([f"{name}/{target}"] if target else []) + [name]]
        allowed = next((allowed[key] for key in keys if key in allowed), None)
    return [str(a) for a in allowed] if isinstance(allowed, list) else []


def as_date(value: object) -> date | None:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        return None


def today() -> date:
    override = os.environ.get("EXCEPTIONS_TODAY")
    if override:
        parsed = as_date(override)
        if not parsed:
            raise Failure(f"EXCEPTIONS_TODAY={override} is not a YYYY-MM-DD date")
        return parsed
    return date.today()


def load_registry() -> list[Entry]:
    entries = []
    for raw in load_yaml(REGISTRY).get("exceptions") or []:
        raw = raw if isinstance(raw, dict) else {}
        controls = raw.get("controls") if isinstance(raw.get("controls"), dict) else {}
        entries.append(
            Entry(
                id=str(raw.get("id") or ""),
                title=squash(raw.get("title")),
                kind=str(raw.get("kind") or ""),
                risk=str(raw.get("risk") or ""),
                status=str(raw.get("status") or ""),
                controls={str(k): [str(c) for c in (v if isinstance(v, list) else [v])] for k, v in controls.items()},
                reason=squash(raw.get("reason")),
                mitigation=squash(raw.get("mitigation")),
                decided_by=squash(raw.get("decided_by")),
                decided_on=as_date(raw.get("decided_on")),
                review_by=as_date(raw.get("review_by")),
                findings=raw.get("findings"),
                raw=raw,
            )
        )
    return entries


def entry_problems(entry: Entry, on: date) -> list[str]:
    """What is wrong with one registry entry on its own, as of a date."""
    problems = []
    where = entry.id or "an entry with no id"
    if not EXCEPTION_ID.fullmatch(entry.id):
        problems.append(f"{where}: the id must look like EX-001")
    for name in ("title", "reason", "decided_by"):
        if not getattr(entry, name):
            problems.append(f"{where}: no {name}")
    if entry.kind not in KINDS:
        problems.append(f"{where}: kind must be one of {', '.join(KINDS)}")
    if entry.risk not in RISKS:
        problems.append(f"{where}: risk must be one of {', '.join(RISKS)}")
    if entry.status not in STATUSES:
        problems.append(f"{where}: status must be one of {', '.join(STATUSES)}")
    if entry.kind == "deviation" and not entry.mitigation:
        problems.append(f"{where}: a deviation needs a mitigation: what reduces the risk, or what a deployment must do")

    if not entry.decided_on or not entry.review_by:
        problems.append(f"{where}: decided_on and review_by must be YYYY-MM-DD dates")
    else:
        if entry.decided_on > on:
            problems.append(f"{where}: decided_on {entry.decided_on} is in the future")
        if entry.review_by <= entry.decided_on:
            problems.append(f"{where}: review_by must be after decided_on")
        elif (entry.review_by - entry.decided_on).days > MAX_REVIEW_DAYS:
            problems.append(f"{where}: review_by is more than a year after decided_on; decide again at least yearly")
        if entry.active and entry.review_by < on:
            problems.append(
                f"{where}: its review was due on {entry.review_by}. Review it: record the new decision with today's "
                f"decided_on and a new review_by, or retire it"
            )

    if entry.status == "retired" and (not as_date(entry.raw.get("retired_on")) or not squash(entry.raw.get("retired_reason"))):
        problems.append(f"{where}: a retired entry needs retired_on and retired_reason")

    if not entry.controls or not any(entry.controls.values()):
        problems.append(f"{where}: controls must map each image to the CIS controls it covers there")
    for key, controls in entry.controls.items():
        for control in controls:
            if not CONTROL.fullmatch(control):
                problems.append(f"{where}: {key} control {control!r} is not a CIS control number such as 1.4.1")
        if len(set(controls)) != len(controls):
            problems.append(f"{where}: {key} lists a control twice")

    if entry.findings is not None:
        findings = entry.findings if isinstance(entry.findings, dict) else {}
        allowed = findings.get("allowed")
        try:
            groups = re.compile(str(findings.get("pattern", ""))).groups
        except re.error as error:
            problems.append(f"{where}: findings.pattern does not compile: {error}")
        else:
            if groups != 1:
                problems.append(f"{where}: findings.pattern needs exactly one capture group, the finding")
        lists = list(allowed.values()) if isinstance(allowed, dict) else [allowed]
        if not lists or not all(isinstance(a, list) and a for a in lists):
            problems.append(f"{where}: findings.allowed must list the findings the exception accepts, or map each image to its list")
        elif isinstance(allowed, dict):
            images = {key.partition("/")[0] for key in entry.controls}
            # A key is an image the entry covers, or one of its targets (<image>/<target>).
            for name in sorted(n for n in map(str, allowed) if n.partition("/")[0] not in images):
                problems.append(f"{where}: findings.allowed names {name}, which the entry does not cover")
    return problems


def registry_problems(entries: list[Entry], on: date) -> list[str]:
    """Everything wrong with the registry, including against the images and their pinned roles."""
    problems = []
    names = set(image_names())
    seen: set[str] = set()
    # (image, control) to the (entry, target) pairs covering it; an empty
    # target means every target.
    coverage: dict[tuple[str, str], list[tuple[str, str]]] = {}
    previous = ""
    for entry in entries:
        problems += entry_problems(entry, on)
        if entry.id in seen:
            problems.append(f"{entry.id}: the id is used twice")
        if previous and natural_key(entry.id) < natural_key(previous):
            problems.append(f"{entry.id}: keep entries in id order (it comes after {previous})")
        seen.add(entry.id)
        previous = entry.id
        if not entry.active:
            continue
        for key, controls in entry.controls.items():
            name, _, target = key.partition("/")
            if name not in names:
                problems.append(f"{entry.id}: there is no image called {name!r}")
                continue
            image = Image.load(name)
            if target and target not in image.targets():
                problems.append(f"{entry.id}: {name} has no {target!r} target")
            known = role_controls(image)
            for control in controls:
                if control not in known:
                    problems.append(f"{entry.id}: {image.role_name} {image.role['version']} has no control {control} for {name}")
                for other, other_target in coverage.get((name, control), []):
                    if other != entry.id and (not target or not other_target or target == other_target):
                        problems.append(f"{entry.id}: {key} control {control} is already covered by {other}")
                coverage.setdefault((name, control), []).append((entry.id, target))
    # A role image inherits its base's exceptions, so its own must not repeat them.
    for (name, control), covering in coverage.items():
        base = Image.load(name).base
        for entry_id, target in covering if base else []:
            for other, other_target in coverage.get((base.name, control), []):
                if not target or not other_target or target == other_target:
                    problems.append(f"{entry_id}: {name} control {control} is already covered by {other} for its base, {base.name}")
    return problems


def find_entry(entries: list[Entry], entry_id: str) -> Entry | None:
    return next((e for e in entries if e.id == entry_id), None)


def due_soon(entries: list[Entry], on: date) -> list[str]:
    return [
        f"{e.id} ({e.title}) is due for review on {e.review_by}"
        for e in entries
        if e.active and e.review_by and 0 <= (e.review_by - on).days <= REVIEW_WARNING_DAYS
    ]


# The tool catalogue

# A pinned archive's SHA-256, with the version it was pinned for.
SHA256_PIN = re.compile(r"^\s*sha256:\s*\"?([0-9a-f]{64})\"?\s*#\s*(\S+)\s*$", re.MULTILINE)


def load_catalogue() -> dict[str, dict]:
    tools = load_yaml(CATALOGUE).get("tools") or {}
    return {str(name): (spec if isinstance(spec, dict) else {}) for name, spec in tools.items()}


def tool_blocks(text: str) -> dict[str, str]:
    """Each tool's lines in tools/tools.yml, by name, to check and rewrite its pins in place."""
    blocks: dict[str, str] = {}
    name = None
    for line in text.splitlines(keepends=True):
        match = re.match(r"^  ([\w.-]+):\s*$", line)
        if match:
            name = match.group(1)
            blocks[name] = ""
        elif re.match(r"^\S", line):
            name = None
        if name:
            blocks[name] += line
    return blocks


def image_tools(image: Image, catalogue: dict[str, dict]) -> list[str]:
    """The tools an image installs, in install order: each one after the tools it requires."""
    order: list[str] = []
    visiting: list[str] = []

    def visit(name: str) -> None:
        if name in order:
            return
        if name not in catalogue:
            raise Failure(f"{image.name}: tool {name!r} is not in tools/tools.yml")
        if name in visiting:
            raise Failure(f"tools/tools.yml: {name} requires itself, through {', '.join(visiting)}")
        visiting.append(name)
        for required in catalogue[name].get("requires") or []:
            visit(str(required))
        visiting.pop()
        order.append(name)

    for name in image.spec.get("tools") or []:
        visit(str(name))
    return order


def fill(template: object, tool: dict) -> str:
    return str(template).replace("{version}", str(tool.get("version", "")))


def python_interpreter(name: str, catalogue: dict[str, dict]) -> str:
    """The interpreter a python tool runs on: the one the package tool it requires names."""
    for required in catalogue[name].get("requires") or []:
        interpreter = (catalogue.get(str(required)) or {}).get("interpreter")
        if interpreter:
            return str(interpreter)
    return ""


def psmodule_url(tool: dict) -> str:
    return f"{PSGALLERY}/package/{tool['module']}/{tool['version']}"


def links_pwsh(name: str, catalogue: dict[str, dict]) -> bool:
    return "pwsh" in ((catalogue.get(name) or {}).get("links") or {})


def render_tool(name: str, catalogue: dict[str, dict]) -> dict:
    """One tool as the Ansible tools step and the test take it."""
    tool = catalogue[name]
    out: dict = {"name": name, "method": tool["method"]}
    for key in ("packages", "files", "extract_to", "links", "command", "commands", "modules", "module", "environment", "configure", "package", "tenv", "path", "group", "members"):
        if key in tool:
            out[key] = tool[key]
    if "expect" in tool:
        out["expect"] = [str(e) for e in tool["expect"]] if isinstance(tool["expect"], list) else [str(tool["expect"])]
    if "check" in tool:
        out["check"] = [str(c) for c in tool["check"]] if isinstance(tool["check"], list) else [str(tool["check"])]
    if "version" in tool:
        out["version"] = str(tool["version"])
    if tool["method"] in ("archive", "binary"):
        out["url"] = fill(tool["url"], tool)
    if tool["method"] == "psmodule":
        out["url"] = psmodule_url(tool)
    if tool["method"] in SHA256_METHODS:
        out["sha256"] = str(tool["sha256"])
    if tool["method"] == "role":
        # A role's version is the role's release, not the software's, so the test's check of a
        # tool's version must not look for it in the check's output; the role's tests check the
        # software instead.
        out["role_version"] = out.pop("version")
        out["role_path"] = str(pinned_role_dir(str(tool["repo"])))
        out["role_vars"] = dict(tool.get("vars") or {})
        if isinstance(tool.get("tests"), dict):
            out["tests"] = {
                "role_path": str(pinned_role_dir(str(tool["tests"]["repo"]))),
                "role_vars": dict(tool["tests"].get("vars") or {}),
            }
    if tool["method"] == "python":
        out["lock"] = str(LOCKS / f"{name}.txt")
        out["interpreter"] = python_interpreter(name, catalogue)
    if "repo_files" in tool:
        out["repo_files"] = {str(dest): str(ROOT / str(src)) for dest, src in tool["repo_files"].items()}
    return out


def catalogue_problems(catalogue: dict[str, dict]) -> list[str]:
    """Everything wrong with tools/tools.yml."""
    problems = []
    blocks = tool_blocks(CATALOGUE.read_text(encoding="utf-8"))
    for name, tool in catalogue.items():
        where = f"tools/tools.yml {name}"
        method = tool.get("method")
        if method not in METHODS:
            problems.append(f"{where}: method must be one of {', '.join(METHODS)}")
            continue
        if not tool.get("description"):
            problems.append(f"{where}: no description")
        requires = [str(r) for r in tool.get("requires") or []]
        for required in requires:
            if required not in catalogue:
                problems.append(f"{where}: requires {required}, which is not in the catalogue")
        version = str(tool.get("version") or "")
        if method == "package":
            packages = tool.get("packages")
            if not isinstance(packages, dict) or not all(isinstance(packages.get(f), list) and packages.get(f) for f in FAMILIES):
                problems.append(f"{where}: packages must list the packages for each of {', '.join(FAMILIES)}")
        elif method in ("archive", "binary", "python", "tenv", "psmodule", "role") and not version:
            problems.append(f"{where}: a {method} tool needs a pinned version")
        elif version and not re.search(r"#\s*renovate:[^\n]*\n\s*version:", blocks.get(name, "")):
            problems.append(f"{where}: put a `# renovate:` comment on the line above version, so Renovate bumps it")

        if method in SHA256_METHODS:
            pin = SHA256_PIN.search(blocks.get(name, ""))
            if not pin:
                problems.append(f"{where}: no sha256 pinned: run `just pin-tools {name}`")
            elif pin.group(2) != version:
                problems.append(f"{where}: sha256 was pinned for {pin.group(2)}, not {version}: run `just pin-tools {name}`")
        if method in ("archive", "binary"):
            if "{version}" not in str(tool.get("url", "")):
                problems.append(f"{where}: url must contain {{version}}")
            signed = [key for key in ("signature", "signing_key", "fingerprint") if tool.get(key)]
            if signed and len(signed) != 3:
                problems.append(f"{where}: a signed checksums file needs all of signature, signing_key and fingerprint")
            if signed and not tool.get("checksums"):
                problems.append(f"{where}: signature is the checksums file's, so name the checksums too")
            if tool.get("fingerprint") and not re.fullmatch(r"[0-9A-F]{40}", str(tool["fingerprint"])):
                problems.append(f"{where}: fingerprint must be the signing key's full fingerprint, 40 hex digits in capitals")
        if method == "archive":
            files = tool.get("files")
            extract_to = tool.get("extract_to")
            links = tool.get("links")
            if extract_to is not None and not (isinstance(extract_to, str) and extract_to.startswith("/opt/")):
                problems.append(f"{where}: extract_to must be a directory under /opt")
            if extract_to is None and (not isinstance(files, dict) or not files):
                problems.append(f"{where}: files must map each command to its path in the archive, or extract_to name where the whole archive goes")
            if links is not None and (extract_to is None or not isinstance(links, dict) or not links):
                problems.append(f"{where}: links must map each command to its path under extract_to")
        if method == "binary" and not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", str(tool.get("command") or "")):
            problems.append(f"{where}: command must name the binary in /usr/local/bin")
        if method == "role":
            pins = [("", tool)] + ([("tests.", tool["tests"])] if "tests" in tool else [])
            for prefix, pin in pins:
                if not isinstance(pin, dict):
                    problems.append(f"{where}: {prefix or 'the entry'} must be a mapping")
                    continue
                if not re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+", str(pin.get("repo") or "")):
                    problems.append(f"{where}: {prefix}repo must be the role's GitHub repository, https://github.com/<owner>/<name>")
                if not pin.get("version"):
                    problems.append(f"{where}: {prefix}version must be the role's release tag")
                if not re.fullmatch(r"[0-9a-f]{40}", str(pin.get("commit") or "")):
                    problems.append(f"{where}: {prefix}commit must be the full commit the tag points at: run `just pin-tools {name}`")
                if pin.get("vars") is not None and not isinstance(pin.get("vars"), dict):
                    problems.append(f"{where}: {prefix}vars must map each of the role's variables to its value")
            if "tests" in tool and not re.search(r"\n    tests:\n(?:      .*\n)*?\s*#\s*renovate:[^\n]*\n\s*version:", blocks.get(name, "")):
                problems.append(f"{where}: put a `# renovate:` comment on the line above tests.version, so Renovate bumps it")
        elif "tests" in tool:
            problems.append(f"{where}: only a role tool has tests (a role to test it with)")
        if method == "psmodule":
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", str(tool.get("module") or "")):
                problems.append(f"{where}: no module, the name on the PowerShell Gallery")
            if not any(links_pwsh(r, catalogue) for r in requires):
                problems.append(f"{where}: must require the tool that installs PowerShell")
        if method == "python":
            if not tool.get("package"):
                problems.append(f"{where}: no package, the name on PyPI")
            if not tool.get("commands") and not tool.get("modules"):
                problems.append(f"{where}: list its commands, or the modules to run as commands")
            if "uv" not in requires:
                problems.append(f"{where}: a python tool installs with uv, so it must require uv")
            if not re.search(r"python(\d+\.\d+)$", python_interpreter(name, catalogue)):
                problems.append(f"{where}: must require a package tool that names its interpreter, such as python")
            extra = tool.get("with")
            if extra is not None and (
                not isinstance(extra, dict) or not extra or not all(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", str(p)) and v for p, v in extra.items())
            ):
                problems.append(f"{where}: with must map each package to install alongside it, its name on PyPI, to a version")
            for package in extra if isinstance(extra, dict) else {}:
                if not re.search(rf"#\s*renovate:[^\n]*\n\s*{re.escape(str(package))}:", blocks.get(name, "")):
                    problems.append(f"{where}: put a `# renovate:` comment on the line above {package} in with, so Renovate bumps it")
            lock = LOCKS / f"{name}.txt"
            if not lock.is_file():
                problems.append(f"{where}: no {lock.relative_to(ROOT)}: run `just pin-tools {name}`")
            elif tool.get("package") and not python_lock_current(name, tool):
                pinned = ", ".join(f"{p} {v}" for p, v in python_requirements(tool).items())
                problems.append(f"{where}: {lock.relative_to(ROOT)} is not for {pinned}: run `just pin-tools {name}`")
        elif "with" in tool:
            problems.append(f"{where}: only a python tool installs packages with it")
        if method == "tenv":
            if not any("tenv" in ((catalogue.get(r) or {}).get("files") or {}) for r in requires):
                problems.append(f"{where}: must require the tool that installs tenv")
            if not tool.get("tenv"):
                problems.append(f"{where}: no tenv, the tenv subcommand for the tool, such as tf")

        if method == "directory":
            if not (isinstance(tool.get("path"), str) and tool["path"].startswith("/opt/")):
                problems.append(f"{where}: path must be a directory under /opt")
            if not (isinstance(tool.get("group"), str) and re.fullmatch(r"[a-z_][a-z0-9_-]*", tool["group"])):
                problems.append(f"{where}: group must be a group name")
            members = tool.get("members")
            if not isinstance(members, list) or not members or not all(isinstance(m, str) and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.-]*", m) for m in members):
                problems.append(f"{where}: members must list the account names that may write to it")
            if not any(((catalogue.get(r) or {}).get("packages") or {}).get("Debian") == ["acl"] for r in requires):
                problems.append(f"{where}: must require the acl tool, for its default ACLs")
        if "expect" in tool and not (isinstance(tool["expect"], str) or (isinstance(tool["expect"], list) and all(isinstance(e, str) for e in tool["expect"]))):
            problems.append(f"{where}: expect must be a string, or a list of them, that the checks' output must contain")

        environment = tool.get("environment")
        if environment is not None and (not isinstance(environment, dict) or not all(isinstance(v, str) for v in environment.values())):
            problems.append(f"{where}: environment must map each variable to a quoted string")
        configure = tool.get("configure")
        if configure is not None and (not isinstance(configure, dict) or not all(str(p).startswith("/") and isinstance(c, str) for p, c in configure.items())):
            problems.append(f"{where}: configure must map each absolute path to the file's content")
        for dest, src in (tool.get("repo_files") or {}).items():
            if not str(dest).startswith("/") or not (ROOT / str(src)).is_file():
                problems.append(f"{where}: repo_files must map an absolute path in the image to a file in this repository")
        if "check" in tool and not isinstance(tool["check"], (str, list)):
            problems.append(f"{where}: check must be a command, or a list of them")
    return problems


def checksums_text(path: Path) -> str:
    """A checksums file, in UTF-8 or, as PowerShell's are, UTF-16 with a byte order mark."""
    data = path.read_bytes()
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return data.decode("utf-16")
    return data.decode("utf-8-sig")


def pin_archive(name: str, tool: dict) -> tuple[str, list[str]]:
    """Download a tool's archive or binary and return its SHA-256 and what it was checked against."""
    url = fill(tool["url"], tool)
    asset = url.rsplit("/", 1)[-1]
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        download(url, work / asset)
        digest = hashlib.sha256((work / asset).read_bytes()).hexdigest()
        checked: list[str] = []
        if tool.get("checksums"):
            sums_url = fill(tool["checksums"], tool)
            download(sums_url, work / "checksums")
            if tool.get("signature"):
                download(fill(tool["signature"], tool), work / "checksums.sig")
                download(str(tool["signing_key"]), work / "signing-key")
                verify_signature(work / "checksums", work / "checksums.sig", work / "signing-key", str(tool["fingerprint"]))
            # Listed by its path from the checksums file's directory, which is
            # just its name when the two sit side by side.
            folder = sums_url.rsplit("/", 1)[0] + "/"
            listed_as = url.removeprefix(folder) if url.startswith(folder) else asset
            listed = [
                line.split()[0]
                for line in checksums_text(work / "checksums").splitlines()
                if len(line.split()) >= 2 and line.split()[-1].lstrip("*").removeprefix("./") == listed_as
            ]
            if not listed:
                raise Failure(f"{name}: {listed_as} is not in the vendor's checksums at {sums_url}")
            if listed[0].lower() != digest:
                raise Failure(f"{name}: {asset} has SHA-256 {digest}, but the vendor's checksums say {listed[0]}")
            checked.append("the vendor's signed checksums" if tool.get("signature") else "the vendor's checksums")
    release = GITHUB_RELEASE.match(url)
    if release:
        # GitHub's own SHA-256 of the asset, taken when it was uploaded, and
        # the vendor's in the release notes where it publishes it there.
        repository, tag, _ = release.groups()
        data = github_api(f"repos/{repository}/releases/tags/{tag}")
        recorded = next((a.get("digest") for a in data.get("assets") or [] if a.get("name") == asset), None)
        if recorded and recorded != f"sha256:{digest}":
            raise Failure(f"{name}: {asset} has SHA-256 {digest}, but GitHub recorded {recorded} when it was uploaded")
        if recorded:
            checked.append("GitHub's digest")
        marker = tool.get("release_notes_sha256")
        if marker:
            noted = re.search(rf"BEGIN SHA {re.escape(str(marker))} -->\s*([0-9a-f]{{64}})", data.get("body") or "")
            if not noted:
                raise Failure(f"{name}: the release notes for {tag} give no SHA-256 for {marker}")
            if noted.group(1) != digest:
                raise Failure(f"{name}: {asset} has SHA-256 {digest}, but the release notes say {noted.group(1)}")
            checked.append("the release notes")
    if not checked:
        print(f"images.py: warning: {name}: nothing to check {asset} against; pinned to its own SHA-256", file=sys.stderr)
    return digest, checked


def pin_psmodule(name: str, tool: dict) -> tuple[str, list[str]]:
    """Download a PowerShell module's package from the Gallery and return its
    SHA-256, once its SHA-512 matches the hash the Gallery lists for it."""
    module, version = str(tool["module"]), str(tool["version"])
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        download(psmodule_url(tool), work / "package.nupkg")
        data = (work / "package.nupkg").read_bytes()
        download(f"{PSGALLERY}/Packages(Id='{module}',Version='{version}')", work / "entry.xml")
        entry = (work / "entry.xml").read_text(encoding="utf-8")
    listed = re.search(r"<d:PackageHash>([^<]+)</d:PackageHash>", entry)
    algorithm = re.search(r"<d:PackageHashAlgorithm>([^<]+)</d:PackageHashAlgorithm>", entry)
    if not listed or not algorithm or algorithm.group(1).upper() != "SHA512":
        raise Failure(f"{name}: the PowerShell Gallery lists no SHA-512 for {module} {version}")
    got = base64.b64encode(hashlib.sha512(data).digest()).decode()
    if got != listed.group(1):
        raise Failure(f"{name}: {module} {version} has SHA-512 {got}, but the PowerShell Gallery lists {listed.group(1)}")
    return hashlib.sha256(data).hexdigest(), ["the PowerShell Gallery's hash"]


def pin_python(name: str, tool: dict, catalogue: dict[str, dict]) -> None:
    """Write a python tool's hash-locked requirements, for its interpreter's Python on Linux x86-64."""
    uv = shutil.which("uv")
    if not uv:
        raise Failure("uv is not on PATH")
    python = re.search(r"python(\d+\.\d+)$", python_interpreter(name, catalogue))
    if not python:
        raise Failure(f"{name}: no interpreter to lock for")
    LOCKS.mkdir(parents=True, exist_ok=True)
    lock = LOCKS / f"{name}.txt"
    # Wheels only, because /tmp is noexec on every image, and built for
    # glibc 2.34, RHEL 9's, the oldest of the base images'.
    subprocess.run(
        [uv, "pip", "compile", "-", "--no-config", "--quiet", "--generate-hashes", "--only-binary", ":all:",
         "--python-version", python.group(1), "--python-platform", "x86_64-manylinux_2_34",
         "--custom-compile-command", f"just pin-tools {name}", "--output-file", str(lock)],
        input="".join(f"{p}=={v}\n" for p, v in python_requirements(tool).items()), text=True, check=True, capture_output=True,
    )
    pinned = ", ".join(f"{p} {v}" for p, v in python_requirements(tool).items())
    print(f"{name}: locked {pinned} for Python {python.group(1)} in {lock.relative_to(ROOT)}", file=sys.stderr)


# Commands


def cmd_list(_: argparse.Namespace) -> None:
    for name in image_names():
        print(name)


def cmd_targets(args: argparse.Namespace) -> None:
    for target in Image.load(args.image).targets():
        print(target)


def audit_binary(image: Image) -> tuple[str, str]:
    """The goss URL and SHA-256, for x86-64, that the pinned lockdown role names in its defaults."""
    defaults = load_yaml(image.role_dir / "defaults" / "main" / "audit.yml")
    version = defaults.get("audit_bin_version") or {}
    url = str(defaults.get("audit_bin_url", "")).replace("{{ audit_bin_version.release }}", str(version.get("release", ""))) + "AMD64"
    checksum = str(version.get("AMD64_checksum", "")).removeprefix("sha256:")
    if "{{" in url or not url.startswith("https://") or not re.fullmatch(r"[0-9a-f]{64}", checksum):
        raise Failure(f"{image.role_name}: cannot read the goss URL and checksum from its defaults (got {url!r}, {checksum!r})")
    return url, checksum


def fetch_audit_binary(image: Image) -> Path:
    """Download goss on the build host, with retries, checked against the role's own pinned SHA-256."""
    url, checksum = audit_binary(image)
    dest = CACHE / "audit" / f"goss-linux-amd64-{checksum[:16]}"
    if dest.is_file() and hashlib.sha256(dest.read_bytes()).hexdigest() == checksum:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "goss"
        download(url, work)
        actual = hashlib.sha256(work.read_bytes()).hexdigest()
        if actual != checksum:
            raise Failure(f"goss from {url}: SHA-256 {actual} does not match {image.role_name}'s pinned {checksum}")
        shutil.move(work, dest)
    dest.chmod(0o755)
    print(f"Fetched goss for {image.role_name} (SHA-256 checked against the role's pin)", file=sys.stderr)
    return dest


def cmd_audit_binary(args: argparse.Namespace) -> None:
    image = Image.load(args.image)
    url, checksum = audit_binary(image)
    dest = CACHE / "audit" / f"goss-linux-amd64-{checksum[:16]}"
    if not dest.is_file():
        raise Failure(f"goss for {image.role_name} is not fetched: run `just deps {image.name}` first")
    print(dest)


def cmd_audit_archive(args: argparse.Namespace) -> None:
    image = Image.load(args.image)
    if not image.audit_archive.is_file():
        raise Failure(f"{image.audit_name} is not fetched: run `just deps {image.name}` first")
    print(image.audit_archive)


def tools_dir() -> Path:
    # Always inside the repository, locally and in CI, so the justfile and the
    # scripts find the tools in the same step that installed them.
    return Path(os.environ.get("TOOLS_DIR") or ROOT / ".tools")


# A download or git fetch that fails retries this many times, waiting longer
# each time, so a network that fails for a moment does not fail a build.
NETWORK_ATTEMPTS = 5


def retry_wait(attempt: int, what: str, error: object) -> None:
    wait = 10 * attempt
    print(f"images.py: {what} failed ({error}); trying again in {wait}s ({attempt}/{NETWORK_ATTEMPTS})", file=sys.stderr)
    time.sleep(wait)


def download(url: str, dest: Path, headers: dict[str, str] | None = None) -> None:
    request = urllib.request.Request(url, headers={"User-Agent": "libre-devops-packer-images", **(headers or {})})
    for attempt in range(1, NETWORK_ATTEMPTS + 1):
        try:
            with urllib.request.urlopen(request, timeout=120) as response, dest.open("wb") as handle:
                shutil.copyfileobj(response, handle)
            return
        except urllib.error.HTTPError as error:
            # A missing file stays missing; a busy or failing server may not.
            if attempt == NETWORK_ATTEMPTS or (400 <= error.code < 500 and error.code != 429):
                raise
            retry_wait(attempt, f"downloading {url}", error)
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as error:
            if attempt == NETWORK_ATTEMPTS:
                raise
            retry_wait(attempt, f"downloading {url}", error)


# A release asset on GitHub, whose release the API describes.
GITHUB_RELEASE = re.compile(r"^https://github\.com/([\w.-]+/[\w.-]+)/releases/download/([^/]+)/([^/]+)$")


def github_api(path: str) -> dict:
    """GET from the GitHub API, with GITHUB_TOKEN or GH_TOKEN if set, for the rate limit."""
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with tempfile.TemporaryDirectory() as tmp:
        download(f"https://api.github.com/{path}", Path(tmp) / "response.json", headers)
        return json.loads((Path(tmp) / "response.json").read_text(encoding="utf-8"))


def verify_signature(signed: Path, signature: Path, key: Path, fingerprint: str) -> None:
    """Check a file carries a valid signature from the key with this
    fingerprint. The key file is only where the key comes from: a key with
    any other fingerprint in it proves nothing."""
    with tempfile.TemporaryDirectory() as home:
        gpg = ["gpg", "--batch", "--no-tty", "--homedir", home]
        subprocess.run([*gpg, "--quiet", "--import", str(key)], check=True, capture_output=True)
        result = subprocess.run([*gpg, "--status-fd", "1", "--verify", str(signature), str(signed)], capture_output=True, text=True)
    # VALIDSIG <signing subkey> ... <primary key fingerprint>
    primaries = [line.split()[-1] for line in result.stdout.splitlines() if line.startswith("[GNUPG:] VALIDSIG ")]
    if result.returncode != 0 or fingerprint not in primaries:
        raise Failure(f"{signed.name}: no valid signature from the key {fingerprint}\n{result.stderr}")


def verify_hashicorp_signature(sums: Path, signature: Path) -> None:
    """Check the checksums file is signed by HashiCorp's release key."""
    verify_signature(sums, signature, ROOT / "keys" / "hashicorp.asc", HASHICORP_FINGERPRINT)


def cmd_tools(args: argparse.Namespace) -> None:
    """Install the build's own pinned tools into .tools/bin: Packer, gitleaks, or both."""
    bin_dir = tools_dir() / "bin"
    bin_dir.mkdir(parents=True, exist_ok=True)
    for name in args.tools or ["packer", "gitleaks"]:
        {"packer": install_packer, "gitleaks": install_gitleaks}[name](bin_dir)
    finish_tools(bin_dir)


def pinned_tool_version(name: str) -> str:
    return str(load_yaml(ROOT / "versions.yml")["tools"][name])


def installed_version(binary: Path, argument: str) -> str:
    if not binary.is_file():
        return ""
    return subprocess.run([str(binary), argument], capture_output=True, text=True).stdout


def install_packer(bin_dir: Path) -> None:
    version = pinned_tool_version("packer")
    packer = bin_dir / "packer"
    if installed_version(packer, "version").startswith(f"Packer v{version}"):
        return

    arch = {"x86_64": "amd64", "amd64": "amd64", "aarch64": "arm64", "arm64": "arm64"}[platform.machine().lower()]
    base = f"https://releases.hashicorp.com/packer/{version}"
    archive = f"packer_{version}_linux_{arch}.zip"
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        sums, signature = work / "SHA256SUMS", work / "SHA256SUMS.sig"
        download(f"{base}/packer_{version}_SHA256SUMS", sums)
        download(f"{base}/packer_{version}_SHA256SUMS.sig", signature)
        verify_hashicorp_signature(sums, signature)
        expected = next((line.split()[0] for line in sums.read_text().splitlines() if line.endswith(f"  {archive}")), None)
        if not expected:
            raise Failure(f"{archive} is not in HashiCorp's checksums for Packer {version}")
        download(f"{base}/{archive}", work / archive)
        actual = hashlib.sha256((work / archive).read_bytes()).hexdigest()
        if actual != expected:
            raise Failure(f"{archive}: SHA-256 {actual} does not match HashiCorp's {expected}")
        with zipfile.ZipFile(work / archive) as bundle:
            bundle.extract("packer", work)
        shutil.move(work / "packer", packer)
        packer.chmod(0o755)
    print(f"Installed Packer {version} (signature and SHA-256 checked)", file=sys.stderr)


def install_gitleaks(bin_dir: Path) -> None:
    """gitleaks signs nothing, so its archive must match both its checksums file and GitHub's recorded digest."""
    version = pinned_tool_version("gitleaks")
    gitleaks = bin_dir / "gitleaks"
    if installed_version(gitleaks, "version").strip() == version:
        return

    arch = {"x86_64": "x64", "amd64": "x64", "aarch64": "arm64", "arm64": "arm64"}[platform.machine().lower()]
    tag = f"v{version}"
    base = f"https://github.com/gitleaks/gitleaks/releases/download/{tag}"
    archive = f"gitleaks_{version}_linux_{arch}.tar.gz"
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        download(f"{base}/gitleaks_{version}_checksums.txt", work / "checksums.txt")
        download(f"{base}/{archive}", work / archive)
        actual = hashlib.sha256((work / archive).read_bytes()).hexdigest()
        listed = next((line.split()[0] for line in (work / "checksums.txt").read_text().splitlines() if line.split()[-1:] == [archive]), None)
        if listed != actual:
            raise Failure(f"{archive}: SHA-256 {actual} does not match the release's checksums ({listed or 'not listed'})")
        assets = github_api(f"repos/gitleaks/gitleaks/releases/tags/{tag}").get("assets") or []
        recorded = next((a.get("digest") for a in assets if a.get("name") == archive), None)
        if recorded != f"sha256:{actual}":
            raise Failure(f"{archive}: SHA-256 {actual} does not match GitHub's recorded {recorded or 'nothing'}")
        with tarfile.open(work / archive) as bundle:
            member = bundle.getmember("gitleaks")
            if not member.isfile():
                raise Failure(f"{archive}: gitleaks is not a regular file")
            bundle.extract(member, work, filter="data")
        shutil.move(work / "gitleaks", gitleaks)
        gitleaks.chmod(0o755)
    print(f"Installed gitleaks {version} (SHA-256 checked against the release's checksums and GitHub's digest)", file=sys.stderr)


def finish_tools(bin_dir: Path) -> None:
    print(bin_dir)


def git(*args: str, cwd: Path | None = None) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def git_network(*args: str, cwd: Path | None = None, clean: Path | None = None) -> str:
    """A git command that reaches the network (clone or fetch), retried. `clean` is removed before each retry."""
    for attempt in range(1, NETWORK_ATTEMPTS + 1):
        try:
            return git(*args, cwd=cwd)
        except subprocess.CalledProcessError as error:
            if attempt == NETWORK_ATTEMPTS:
                raise
            if clean is not None:
                shutil.rmtree(clean, ignore_errors=True)
            retry_wait(attempt, f"git {args[0]}", (error.stderr or "").strip().splitlines()[-1:] or error)
    raise AssertionError("unreachable")


def cmd_deps(args: argparse.Namespace) -> None:
    for name in args.images or image_names():
        image = Image.load(name)
        fetch_role(image)
        fetch_audit(image)
        fetch_audit_binary(image)
    # The catalogue's roles, their test roles and the report role, so any image can use them and
    # validation can find them.
    for pin in catalogue_roles(load_catalogue()):
        fetch_pinned_role(pin["repo"], pin["version"], pin["commit"])


def role_date(image: Image) -> str:
    """When the pinned role release was committed, as an ISO 8601 timestamp."""
    return git("log", "-1", "--format=%cI", "HEAD", cwd=image.role_dir)


def matching_audit_commit(image: Image) -> tuple[str, str]:
    """The last commit on the audit branch at or before the role release.

    The lockdown teams update the audit content first and release the role
    after, so the head of the audit branch often expects variables the
    released role does not pass yet. The commit that matches a role release is
    the last one before it.
    """
    audit = image.audit
    history = CACHE / "audit" / f"{image.audit_name}.git"
    if history.is_dir():
        git_network("fetch", "--quiet", "--filter=blob:none", "origin", f"+refs/heads/{audit['branch']}:refs/heads/{audit['branch']}", cwd=history)
    else:
        history.parent.mkdir(parents=True, exist_ok=True)
        git_network("clone", "--quiet", "--bare", "--filter=blob:none", "--single-branch", "--branch", audit["branch"], audit["repo"], str(history), clean=history)
    released = role_date(image)
    commit = git("rev-list", "-1", f"--before={released}", f"refs/heads/{audit['branch']}", cwd=history)
    if not commit:
        raise Failure(f"{image.audit_name} has no commit on {audit['branch']} before {image.role_name} {image.role['version']} ({released})")
    return commit, git("log", "-1", "--format=%cs", commit, cwd=history)


def cmd_pin_audit(args: argparse.Namespace) -> None:
    """Pin each image's audit content to the commit that matches its role release."""
    for name in args.images or image_names():
        image = Image.load(name)
        if image.base:
            print(f"{name}: a role image, so it uses {image.base.name}'s audit content", file=sys.stderr)
            continue
        fetch_role(image)
        commit, date = matching_audit_commit(image)
        if commit == image.audit["commit"]:
            print(f"{name}: {image.audit_name} already pinned to {commit[:12]} ({date})", file=sys.stderr)
            continue
        path = image.path / "image.yml"
        text = path.read_text(encoding="utf-8")
        pattern = re.compile(r"(branch:\s*" + re.escape(str(image.audit["branch"])) + r"\s*\n\s*commit:\s*)[0-9a-f]{40}")
        text, count = pattern.subn(lambda m: m.group(1) + commit, text)
        if count != 1:
            raise Failure(f"{path.relative_to(ROOT)}: could not find the audit commit line to update")
        path.write_text(text, encoding="utf-8")
        print(f"{name}: pinned {image.audit_name} to {commit[:12]} ({date}), to match {image.role_name} {image.role['version']}", file=sys.stderr)


def python_requirements(tool: dict) -> dict[str, str]:
    """A python tool's package and the packages `with` installs alongside it, in one environment, each at its pinned version."""
    extra = tool.get("with")
    return {str(tool.get("package")): str(tool.get("version"))} | ({str(p): str(v) for p, v in extra.items()} if isinstance(extra, dict) else {})


def python_lock_current(name: str, tool: dict) -> bool:
    """The lock pins every package the tool names, each at its version."""
    lock = LOCKS / f"{name}.txt"
    if not lock.is_file():
        return False
    text = lock.read_text(encoding="utf-8")
    return all(
        re.search(rf"^{re.escape(package)}=={re.escape(version)}\b", text, re.MULTILINE | re.IGNORECASE)
        for package, version in python_requirements(tool).items()
    )


def cmd_pin_tools(args: argparse.Namespace) -> None:
    """Pin each download's SHA-256 (archive, binary and psmodule tools) and each python tool's hash-locked requirements.

    Only pins that are missing or were made for another version, unless
    --force: a pin changes when its version does, and not otherwise.
    """
    catalogue = load_catalogue()
    for name in args.tools:
        if name not in catalogue:
            raise Failure(f"no tool called {name!r} in tools/tools.yml")
    text = CATALOGUE.read_text(encoding="utf-8")
    for name in args.tools or list(catalogue):
        tool = catalogue[name]
        if tool.get("method") in SHA256_METHODS and not args.force:
            pin = SHA256_PIN.search(tool_blocks(text)[name])
            if pin and pin.group(2) == str(tool.get("version")):
                print(f"{name}: {tool['version']} already pinned", file=sys.stderr)
                continue
        if tool.get("method") == "python" and not args.force and python_lock_current(name, tool):
            print(f"{name}: {tool['version']} already locked", file=sys.stderr)
            continue
        if tool.get("method") in SHA256_METHODS:
            digest, checked = pin_psmodule(name, tool) if tool["method"] == "psmodule" else pin_archive(name, tool)
            block = tool_blocks(text)[name]
            line = f'    sha256: "{digest}"  # {tool["version"]}'
            updated, count = re.subn(r"^    sha256:.*$", lambda _: line, block, count=1, flags=re.MULTILINE)
            if count != 1:
                raise Failure(f"tools/tools.yml {name}: no sha256 line to update")
            if updated != block:
                text = text.replace(block, updated, 1)
                print(f"{name}: pinned {tool['version']} to SHA-256 {digest[:16]}... (matches {' and '.join(checked) or 'nothing else'})", file=sys.stderr)
            else:
                print(f"{name}: {tool['version']} already pinned, and matches {' and '.join(checked) or 'nothing else'}", file=sys.stderr)
        elif tool.get("method") == "python":
            pin_python(name, tool, catalogue)
        elif tool.get("method") == "role":
            block = tool_blocks(text)[name]
            updated = block
            # The role's own pin is indented four spaces, its tests' six.
            for indent, pin in (("    ", tool), ("      ", tool.get("tests"))):
                if not isinstance(pin, dict):
                    continue
                commit = tag_commit(str(pin["repo"]), str(pin["version"]))
                updated, count = re.subn(rf"^{indent}commit:.*$", lambda _, c=commit, i=indent: f"{i}commit: {c}", updated, count=1, flags=re.MULTILINE)
                if count != 1:
                    raise Failure(f"tools/tools.yml {name}: no commit line to update for {repo_name(str(pin['repo']))}")
                print(f"{name}: {repo_name(str(pin['repo']))} {pin['version']} is {commit[:12]}", file=sys.stderr)
            for module in (tool.get("vars") or {}).get("openvox_modules") or []:
                updated = pin_forge_module(name, updated, module)
            text = text.replace(block, updated, 1)
    CATALOGUE.write_text(text, encoding="utf-8")
    if not args.tools:
        pin_report_role()
        if args.force or not ssg_current():
            pin_ssg()


# The Puppet Forge's API, which lists each release archive's SHA-256.
FORGE_API = "https://forgeapi.puppet.com"


def forge_module_sha256(slug: str, version: str) -> str:
    """A Forge release archive's SHA-256, once the archive downloaded matches what the Forge
    lists for it."""
    listed = get_json(f"{FORGE_API}/v3/releases/{slug}-{version}").get("file_sha256")
    if not re.fullmatch(r"[0-9a-f]{64}", str(listed or "")):
        raise Failure(f"the Forge lists no SHA-256 for {slug} {version}")
    with tempfile.TemporaryDirectory() as tmp:
        archive = Path(tmp) / f"{slug}-{version}.tar.gz"
        download(f"{FORGE_API}/v3/files/{slug}-{version}.tar.gz", archive)
        actual = hashlib.sha256(archive.read_bytes()).hexdigest()
    if actual != listed:
        raise Failure(f"{slug} {version}: the archive's SHA-256 is {actual}, but the Forge lists {listed}")
    return actual


def pin_forge_module(tool: str, block: str, module: dict) -> str:
    """Writes a Forge module's SHA-256 into its entry in a role tool's openvox_modules."""
    slug = str(module.get("name", "")).replace("/", "-")
    version = str(module.get("version", ""))
    digest = forge_module_sha256(slug, version)
    pattern = rf'(- name: {re.escape(str(module["name"]))}\n(?:\s+#.*\n)*\s+version: {re.escape(version)}\n\s+sha256: )"?[0-9a-f]*"?'
    updated, count = re.subn(pattern, lambda match: f'{match.group(1)}"{digest}"', block, count=1)
    if count != 1:
        raise Failure(f"tools/tools.yml {tool}: no sha256 line to update for {slug} {version}")
    print(f"{tool}: {slug} {version} is SHA-256 {digest[:16]}... (matches the Forge's)", file=sys.stderr)
    return updated


def get_json(url: str) -> dict:
    """GET JSON from an API that needs no token, with the usual retries."""
    with tempfile.TemporaryDirectory() as tmp:
        download(url, Path(tmp) / "response.json")
        return json.loads((Path(tmp) / "response.json").read_text(encoding="utf-8"))


def tag_commit(repo: str, version: str) -> str:
    """The commit a release tag points at, following an annotated tag to its commit."""
    output = git_network("ls-remote", "--tags", repo, f"refs/tags/{version}", f"refs/tags/{version}^{{}}")
    refs = {ref: sha for sha, ref in (line.split("\t") for line in output.splitlines() if "\t" in line)}
    commit = refs.get(f"refs/tags/{version}^{{}}") or refs.get(f"refs/tags/{version}")
    if not commit:
        raise Failure(f"{repo_name(repo)} has no tag {version}")
    return commit


def pin_report_role() -> None:
    """Pin the report role in versions.yml to the commit its tag points at."""
    path = ROOT / "versions.yml"
    role = report_role()
    commit = tag_commit(str(role["repo"]), str(role["version"]))
    text = path.read_text(encoding="utf-8")
    updated, count = re.subn(r"^(    commit: )[0-9a-f]*$", lambda m: m.group(1) + commit, text, count=1, flags=re.MULTILINE)
    if count != 1:
        raise Failure("versions.yml test_roles.report has no commit line to update")
    path.write_text(updated, encoding="utf-8")
    print(f"report role: {repo_name(str(role['repo']))} {role['version']} is {commit[:12]}", file=sys.stderr)


def pinned_role_dir(repo: str) -> Path:
    return CACHE / "roles" / repo_name(repo)


def fetch_pinned_role(repo: str, version: str, commit: str) -> Path:
    """Clone a role at its release tag into .cache/roles, refusing it unless the tag still points
    at the pinned commit. Used for the lockdown roles and the catalogue's roles alike."""
    dest = pinned_role_dir(repo)
    marker = dest / ".pinned"
    pin = f"{version} {commit}"
    if marker.is_file() and marker.read_text().strip() == pin:
        return dest
    shutil.rmtree(dest, ignore_errors=True)
    dest.parent.mkdir(parents=True, exist_ok=True)
    git_network("clone", "--quiet", "--depth", "1", "--branch", str(version), repo, str(dest), clean=dest)
    head = git("rev-parse", "HEAD", cwd=dest)
    if head != commit:
        shutil.rmtree(dest)
        raise Failure(f"{repo_name(repo)} tag {version} is now {head}, not the pinned {commit}. Check why before trusting it.")
    marker.write_text(pin + "\n")
    print(f"Fetched {repo_name(repo)} {version} ({head[:12]})", file=sys.stderr)
    return dest


def fetch_role(image: Image) -> None:
    role = image.role
    fetch_pinned_role(role["repo"], str(role["version"]), role["commit"])


def catalogue_roles(catalogue: dict[str, dict]) -> list[dict]:
    """Every role the catalogue pins (each role tool and its tests) and the report role in
    versions.yml, as {repo, version, commit} pins."""
    pins = []
    for tool in catalogue.values():
        if tool.get("method") == "role":
            pins.append(tool)
            if isinstance(tool.get("tests"), dict):
                pins.append(tool["tests"])
    pins.append(report_role())
    return [{"repo": str(p["repo"]), "version": str(p["version"]), "commit": str(p["commit"])} for p in pins]


def report_role() -> dict:
    """The role the test runs after every tool's tests, pinned in versions.yml."""
    return load_yaml(ROOT / "versions.yml")["test_roles"]["report"]


def fetch_audit(image: Image) -> None:
    audit, archive = image.audit, image.audit_archive
    if archive.is_file():
        return
    archive.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        git("init", "--quiet", cwd=work)
        git_network("fetch", "--quiet", "--depth", "1", audit["repo"], audit["commit"], cwd=work)
        head = git("rev-parse", "FETCH_HEAD", cwd=work)
        if head != audit["commit"]:
            raise Failure(f"{image.audit_name}: fetched {head}, not the pinned {audit['commit']}")
        committed, released = git("log", "-1", "--format=%cI", "FETCH_HEAD", cwd=work), role_date(image)
        if datetime.fromisoformat(committed) > datetime.fromisoformat(released):
            raise Failure(
                f"{image.audit_name} {audit['commit'][:12]} ({committed[:10]}) is newer than {image.role_name} "
                f"{image.role['version']} ({released[:10]}), so it can expect variables the role does not pass. "
                f"Run `just pin-audit {image.name}`."
            )
        # The lockdown role unpacks this into /opt and expects /opt/<name>.
        git("archive", "--format=tar.gz", f"--prefix={image.audit_name}/", "-o", str(archive), "FETCH_HEAD", cwd=work)
    print(f"Fetched {image.audit_name} at {audit['commit'][:12]}", file=sys.stderr)


def azure_settings() -> dict:
    """The Azure target's settings: azure.yml, with AZURE_IMAGES_<SETTING> overriding any but tags."""
    settings = load_yaml(AZURE_SETTINGS_FILE)
    unknown = sorted(set(settings) - set(AZURE_SETTINGS))
    missing = sorted(set(AZURE_SETTINGS) - set(settings))
    if unknown or missing:
        raise Failure(f"azure.yml: unknown settings {unknown}, missing {missing}")
    for key in AZURE_SETTINGS:
        override = os.environ.get(f"AZURE_IMAGES_{key.upper()}")
        if override and key != "tags":
            settings[key] = int(override) if key == "os_disk_size_gb" else override
    if not re.fullmatch(r"[a-z0-9]{1,10}", str(settings["name_prefix"])):
        raise Failure("azure.yml name_prefix must be 1 to 10 lower-case letters and digits (gallery names allow no hyphens)")
    if settings["gallery_sharing"] not in ("Private", "Groups"):
        raise Failure("azure.yml gallery_sharing must be Private (this tenant only, through RBAC) or Groups")
    if settings["security_type"] not in ("TrustedLaunch", "TrustedLaunchSupported"):
        raise Failure("azure.yml security_type must be TrustedLaunch (every VM from the image uses Secure Boot and a vTPM) or TrustedLaunchSupported")
    if not re.fullmatch(r"[a-z0-9]{1,6}", str(settings["location_short"])):
        raise Failure("azure.yml location_short must be 1 to 6 lower-case letters and digits")
    return settings


def public_address(placeholder: bool = False) -> str:
    """The build host's public IPv4 address, the only one the Azure build VM lets in over SSH."""
    if placeholder:
        return "203.0.113.10"
    with tempfile.TemporaryDirectory() as tmp:
        download("https://api.ipify.org", Path(tmp) / "ip")
        address = (Path(tmp) / "ip").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"(\d{1,3}\.){3}\d{1,3}", address):
        raise Failure(f"could not find this host's public address (got {address[:40]!r})")
    return address


def azure_names(run_id: str) -> dict:
    """The names of what a run makes, from azure.yml and the run's id. Terraform takes them from
    here, so the clean-up and the stacks always agree."""
    if not re.fullmatch(r"[a-z0-9]{1,20}", run_id):
        raise Failure("the run id must be 1 to 20 lower-case letters and digits")
    settings = azure_settings()
    prefix, short = settings["name_prefix"], settings["location_short"]
    return {
        "resource_group_name": f"rg-{prefix}-{short}-images-{run_id}",
        "gallery_name": f"gal{prefix}{short}images{run_id}",
    }


def azure_definition(image: Image) -> dict:
    """The gallery image definition an image publishes into, from what image.yml already says: the
    identifier is the Libre DevOps publisher, the image's name and its hardening profile."""
    golden = image.golden
    return {
        "os_type": "Windows" if golden.spec.get("family") == "windows" else "Linux",
        "description": str(image.spec.get("description") or image.name),
        "identifier": {"publisher": azure_settings()["publisher"], "offer": image.name, "sku": load_profile(golden, AZURE_TARGET).tag},
    }


def azure_gallery(placeholder: bool = False) -> dict:
    """Where an Azure build publishes: the gallery stage's outputs, written by `just azure-gallery`."""
    if not AZURE_GALLERY_FILE.is_file():
        if placeholder:
            return {
                "gallery_id": "/subscriptions/00000000-0000-0000-0000-000000000000/resourceGroups/rg-placeholder/providers/Microsoft.Compute/galleries/galplaceholder",
                "gallery_name": "galplaceholder",
                "resource_group_name": "rg-placeholder",
                "location": "uksouth",
                "image_version": "1.0.0",
            }
        raise Failure(f"{AZURE_GALLERY_FILE.relative_to(ROOT)} does not exist: run `just azure-gallery` first")
    outputs = json.loads(AZURE_GALLERY_FILE.read_text(encoding="utf-8"))
    return {key: value["value"] for key, value in outputs.items()}


def base_disk(image: Image, target: str, placeholder: bool = False) -> tuple[Path, str]:
    """A role image's starting disk, its base's finished qcow2, and that disk's checksum from the base build."""
    base = image.base
    out = OUTPUT / base.name / target
    disk = out / f"{base.name}.qcow2"
    sums = out / "image.sha256"
    if disk.is_file() and sums.is_file():
        for line in sums.read_text(encoding="utf-8").splitlines():
            parts = line.split()
            if len(parts) == 2 and parts[1] == disk.name and re.fullmatch(r"[0-9a-f]{64}", parts[0]):
                return disk, f"sha256:{parts[0]}"
    if placeholder:
        # For `packer validate`, which needs a value but never reads the disk.
        return disk, "sha256:" + "0" * 64
    raise Failure(f"{image.name} builds on {base.name}, which is not built for {target}: run `just build {base.name} {target}` first")


def cmd_render(args: argparse.Namespace) -> None:
    """Write the hardening vars, the Packer variables and the image record."""
    image = Image.load(args.image)
    if args.target not in image.targets():
        raise Failure(f"{image.name} has no {args.target!r} source (it has: {', '.join(image.targets())})")
    profile = load_profile(image, args.target)
    work = Path(args.workdir)
    work.mkdir(parents=True, exist_ok=True)

    hardening_vars = {"hardening_role": image.role_name, "hardening_profile": profile.tag}
    if profile.keep_modules is not None:
        hardening_vars["hardening_filesystem_modules_keep"] = profile.keep_modules
    if profile.firewall_services is not None:
        hardening_vars["hardening_firewall_services"] = profile.firewall_services
    hardening_vars.update({s.var: s.value for s in profile.settings})
    if score_min_percent(image) is not None:
        hardening_vars["verify_score_min_percent"] = score_min_percent(image)
    hardening_file = work / "hardening.yml"
    hardening_file.write_text(
        "---\n# Rendered by scripts/images.py from images/{0}/hardening. Do not edit.\n{1}".format(
            image.name, yaml.safe_dump(hardening_vars, sort_keys=False)
        ),
        encoding="utf-8",
    )

    catalogue = load_catalogue()
    tools = [render_tool(name, catalogue) for name in image_tools(image, catalogue)]
    environment: dict[str, str] = {}
    for tool in tools:
        environment |= tool.get("environment") or {}
    tools_file = work / "tools.yml"
    tools_file.write_text(
        "---\n# Rendered by scripts/images.py from tools/tools.yml for {0}. Do not edit.\n{1}".format(
            image.name,
            yaml.safe_dump(
                # image_name is there for a role tool's variables to use, as image_target is
                # (Packer passes it): libre_devops.openvox records both as facts.
                {
                    "image_name": image.name,
                    "image_tools": tools,
                    "image_environment": environment,
                    "image_test_report_role": str(pinned_role_dir(str(report_role()["repo"]))),
                },
                sort_keys=False,
            ),
        ),
        encoding="utf-8",
    )

    if args.ssh_key:
        key = Path(args.ssh_key).resolve()
        packer_vars = {
            "output_directory": str(Path(args.output).resolve()),
            "ssh_private_key_file": str(key),
            "ssh_public_key": key.with_suffix(".pub").read_text().strip(),
            "tools_vars_file": str(tools_file.resolve()),
        }
        if args.target == AZURE_TARGET:
            gallery = azure_gallery(placeholder=args.placeholder_base)
            subscription = gallery["gallery_id"].split("/")[2]
            settings = azure_settings()
            packer_vars |= {
                "azure_subscription_id": subscription,
                "azure_location": gallery["location"],
                "azure_vm_size": settings["build_vm_size"],
                "azure_security_type": settings["security_type"],
                "azure_os_disk_size_gb": settings["os_disk_size_gb"],
                "azure_tags": settings["tags"] | {"Image": image.name},
                "azure_allowed_inbound": [public_address(placeholder=args.placeholder_base)],
                "azure_gallery": {
                    "resource_group": gallery["resource_group_name"],
                    "name": gallery["gallery_name"],
                    "image_name": image.name,
                    "image_version": gallery["image_version"],
                },
            }
            if image.base:
                packer_vars["azure_base_image_name"] = image.base.name
            else:
                packer_vars["azure_base"] = image.spec["azure"]["base"]
        elif image.base:
            disk, checksum = base_disk(image, args.target, placeholder=args.placeholder_base)
            packer_vars |= {"base_image": str(disk), "base_image_checksum": checksum}
        else:
            packer_vars |= {
                "iso_urls": image.spec["iso"]["urls"],
                "iso_checksum": f"sha256:{image.spec['iso']['sha256']}",
            }
        if not image.base:
            packer_vars |= {"hardening_vars_file": str(hardening_file.resolve()), "hardening_tags": profile.tag}
        (work / "build.pkrvars.json").write_text(json.dumps(packer_vars, indent=2) + "\n", encoding="utf-8")

    exceptions = [
        {
            "id": e.id,
            "title": e.title,
            "kind": e.kind,
            "risk": e.risk,
            "controls": image_covers(e, image, args.target),
            "decided_on": str(e.decided_on),
            "review_by": str(e.review_by),
        }
        for e in load_registry()
        if e.active and image_covers(e, image, args.target)
    ]
    record: dict = {
        "image": image.name,
        "target": args.target,
        "built": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source_commit": git_head(),
    }
    if image.base:
        base_record = OUTPUT / image.base.name / args.target / "image.json"
        record["base"] = json.loads(base_record.read_text(encoding="utf-8")) if base_record.is_file() else {"image": image.base.name}
    elif args.target == AZURE_TARGET:
        record["marketplace_image"] = image.spec["azure"]["base"]
    else:
        record["iso"] = image.spec["iso"]
    record["tools"] = [{"name": t["name"], "method": t["method"], "version": t.get("version", "base image repositories")} for t in tools]
    record |= {
        "hardening": {
            "role": {"name": image.role_name, **image.role},
            "audit": {"name": image.audit_name, **image.audit},
            "profile": profile.tag,
            "settings": [s.__dict__ for s in profile.settings],
            "filesystem_modules_kept": profile.keep_modules,
            "firewall_services": profile.firewall_services,
            "exceptions": exceptions,
        },
    }
    (work / "image.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")


def git_head() -> str | None:
    try:
        commit = git("rev-parse", "HEAD", cwd=ROOT)
    except subprocess.CalledProcessError:
        return None
    dirty = git("status", "--porcelain", cwd=ROOT)
    return f"{commit}{'-dirty' if dirty else ''}"


def cmd_azure_vars(args: argparse.Namespace) -> None:
    """Write the gallery stage's image definitions as Terraform variables (JSON)."""
    names = args.images or [n for n in image_names() if AZURE_TARGET in Image.load(n).targets()]
    images = {}
    for name in names:
        image = Image.load(name)
        if AZURE_TARGET not in image.targets():
            raise Failure(f"{name} has no {AZURE_TARGET} source")
        images[name] = azure_definition(image)
    settings = azure_settings()
    tfvars = {
        "images": images,
        "location": settings["location"],
        "gallery_sharing": settings["gallery_sharing"],
        "security_type": settings["security_type"],
        "run_id": args.run_id,
        "tags": settings["tags"],
    } | azure_names(args.run_id)
    Path(args.output).write_text(json.dumps(tfvars, indent=2) + "\n", encoding="utf-8")
    print(f"{args.output}: {', '.join(images) or 'no images'}", file=sys.stderr)


def marketplace_versions(base: dict, location: str) -> list[str]:
    """Every version of a Marketplace image in a region, oldest first, from the Azure CLI (retried)."""
    argv = ["az", "vm", "image", "list", "--all", "--location", location, "--publisher", base["publisher"],
            "--offer", base["offer"], "--sku", base["sku"], "--query", "[].version", "--output", "json"]
    for attempt in range(1, NETWORK_ATTEMPTS + 1):
        result = subprocess.run(argv, capture_output=True, text=True)
        if result.returncode == 0:
            versions = {str(v) for v in json.loads(result.stdout or "[]")}
            return sorted(versions, key=lambda v: [int(n) if n.isdigit() else n for n in re.split(r"[.]", v)])
        if attempt == NETWORK_ATTEMPTS:
            raise Failure(f"az vm image list failed: {result.stderr.strip()}")
        retry_wait(attempt, "listing Marketplace image versions", result.stderr.strip()[:200])
    return []


def cmd_pin_azure(args: argparse.Namespace) -> None:
    """Pin each golden image's Marketplace base to its newest version, as pin-tools does for tools."""
    location = azure_settings()["location"]
    names = args.images or [n for n in image_names() if (Image.load(n).spec.get("azure") or {}).get("base")]
    for name in names:
        image = Image.load(name)
        base = (image.spec.get("azure") or {}).get("base")
        if not base:
            raise Failure(f"{name} has no azure.base to pin")
        versions = marketplace_versions(base, location)
        if not versions:
            raise Failure(f"{name}: {base['publisher']}:{base['offer']}:{base['sku']} has no versions in {location}")
        newest = versions[-1]
        if newest == str(base["version"]):
            print(f"{name}: {base['offer']}:{base['sku']} {newest} is the newest", file=sys.stderr)
            continue
        path = image.path / "image.yml"
        text = path.read_text(encoding="utf-8")
        updated, count = re.subn(r"^(    version: )" + re.escape(str(base["version"])) + r"$", lambda m: m.group(1) + newest, text, count=1, flags=re.MULTILINE)
        if count != 1:
            raise Failure(f"{path.relative_to(ROOT)}: could not find azure.base.version {base['version']} to update")
        path.write_text(updated, encoding="utf-8")
        print(f"{name}: pinned {base['offer']}:{base['sku']} to {newest} (was {base['version']})", file=sys.stderr)


def cmd_azure_smoke_vars(args: argparse.Namespace) -> None:
    """Write the smoke test stage's Terraform variables for one image (JSON)."""
    image = Image.load(args.image)
    if AZURE_TARGET not in image.targets():
        raise Failure(f"{image.name} has no {AZURE_TARGET} source")
    settings, gallery = azure_settings(), azure_gallery()
    prefix, short = settings["name_prefix"], settings["location_short"]
    # VM and host names: the image's name without dots, which would make an odd hostname.
    stem = f"{prefix}-{short}-smoke-{image.name.replace('.', '')}"
    tfvars = {
        "location": gallery["location"],
        "resource_group_id": gallery["gallery_id"].split("/providers/")[0],
        "source_image_id": f"{gallery['gallery_id']}/images/{image.name}/versions/{gallery['image_version']}",
        "vm_name": f"vm-{stem}"[:64],
        "vm_size": settings["smoke_vm_size"],
        "network_name": f"vnet-{stem}",
        "nsg_name": f"nsg-{stem}",
        "public_ip_name": f"pip-{stem}",
        "allowed_address": public_address(),
        "tags": settings["tags"] | {"RunId": args.run_id, "Image": image.name},
    }
    Path(args.output).write_text(json.dumps(tfvars, indent=2) + "\n", encoding="utf-8")


def cmd_azure_names(args: argparse.Namespace) -> None:
    """Print one of the names a run makes, for the scripts."""
    print(azure_names(args.run_id)[args.name])


def cmd_validate(args: argparse.Namespace) -> None:
    on = today()
    entries = load_registry()
    problems = [f"exceptions.yml: {p}" for p in registry_problems(entries, on)]
    problems += catalogue_problems(load_catalogue())
    for name in args.images or image_names():
        image = Image.load(name)
        problems.extend(f"{name}: {p}" for p in validate_image(image, entries))
    for warning in due_soon(entries, on):
        print(f"images.py: warning: {warning}", file=sys.stderr)
    if problems:
        raise Failure("\n".join(problems))
    print("Every image definition, hardening profile and exception is valid.", file=sys.stderr)


def validate_tools(image: Image) -> list[str]:
    tools = image.spec.get("tools")
    if tools is None:
        return []
    if not isinstance(tools, list) or not all(isinstance(t, str) for t in tools):
        return ["image.yml tools must list tool names from tools/tools.yml"]
    try:
        image_tools(image, load_catalogue())
    except Failure as error:
        return [str(error)]
    return []


def validate_score(image: Image) -> list[str]:
    """An image's own bar for the CIS score, if it sets one: a share of the rules, 0 to 100."""
    score = image.spec.get("score")
    if score is None:
        return []
    value = score.get("min_percent") if isinstance(score, dict) else None
    if set(score if isinstance(score, dict) else ["?"]) != {"min_percent"} or isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 <= value <= 100:
        return ["image.yml score must be {min_percent: <0 to 100>}"]
    return []


def score_min_percent(image: Image) -> float | None:
    """The image's own bar for the CIS score, or its base's; None for the default in verify/vars.yml."""
    for spec in (image.spec, image.golden.spec):
        if isinstance(spec.get("score"), dict) and "min_percent" in spec["score"]:
            return float(spec["score"]["min_percent"])
    return None


def validate_role_image(image: Image) -> list[str]:
    """A role image: a base that is a golden image, tools, and no hardening of its own."""
    problems = []
    spec = image.spec
    name = str(spec.get("base"))
    if name not in image_names():
        return [f"image.yml base {name!r} is not an image"]
    base = Image.load(name)
    if base.base:
        problems.append(f"image.yml base {name} is a role image; build on a golden image")
    for key in ("iso", "hardening", "azure"):
        if key in spec:
            problems.append(f"image.yml {key}: a role image takes it from its base, {name}")
    if (image.path / "hardening").exists():
        problems.append(f"hardening/: a role image applies its base's hardening, so it has none of its own")
    for target in image.targets():
        if target not in base.targets():
            problems.append(f"source {target!r}: {name} has no {target!r} target to build on")
    if not spec.get("tools"):
        problems.append("image.yml tools: a role image exists to add tools, so list them")
    return problems + validate_tools(image) + validate_score(image)


def validate_image(image: Image, entries: list[Entry]) -> list[str]:
    problems = []
    spec = image.spec
    if spec.get("name") != image.name:
        problems.append(f"image.yml name is {spec.get('name')!r}, not the folder name")
    if "base" in spec:
        return problems + validate_role_image(image)
    problems += validate_tools(image) + validate_score(image)
    iso = spec.get("iso") or {}
    if not iso.get("urls") or not re.fullmatch(r"[0-9a-f]{64}", str(iso.get("sha256", ""))):
        problems.append("image.yml needs iso.urls and a 64 character iso.sha256")
    for key in ("role", "audit"):
        if not re.fullmatch(r"[0-9a-f]{40}", str((spec.get("hardening") or {}).get(key, {}).get("commit", ""))):
            problems.append(f"image.yml hardening.{key}.commit must be a full commit hash")

    targets = image.targets()
    if AZURE_TARGET in targets:
        base = (spec.get("azure") or {}).get("base") or {}
        for key in ("publisher", "offer", "sku", "version"):
            if not isinstance(base.get(key), str) or not base[key]:
                problems.append(f"image.yml azure.base.{key}: the {AZURE_TARGET} target needs the Marketplace image it starts from, pinned")
        if str(base.get("version", "")).lower() == "latest":
            problems.append("image.yml azure.base.version must be a version, not latest")
    elif "azure" in spec:
        problems.append(f"image.yml azure: there is no {AZURE_TARGET} source to use it")
    hardening = image.path / "hardening"
    files = sorted(p.stem for p in hardening.glob("*.yml") if p.stem != "common")
    for target in targets:
        if target not in files:
            problems.append(f"source {target!r} has no hardening/{target}.yml")
    for stray in sorted(set(files) - set(targets)):
        problems.append(f"hardening/{stray}.yml matches no Packer source")

    known = role_defaults(image)

    def check_exception(where: str, entry_id: str, target: str | None, control: str | None = None) -> None:
        """An exception a hardening file names must be active and cover this image (and control)."""
        entry = find_entry(entries, entry_id)
        if not entry:
            problems.append(f"{where}: exception {entry_id} is not in exceptions.yml")
            return
        if not entry.active:
            problems.append(f"{where}: exception {entry_id} is {entry.status}")
        # A setting in common.yml applies to every target, so its exception must too.
        covered = entry.controls.get(image.name, []) if target is None else entry.covers(image.name, target)
        if not covered:
            problems.append(f"{where}: exception {entry_id} does not cover {image.name}{'' if target is None else '/' + target}")
        elif control and control not in covered:
            problems.append(f"{where}: exception {entry_id} does not cover control {control} for {image.name}")

    for path in [hardening / "common.yml", *(hardening / f"{t}.yml" for t in targets)]:
        if not path.is_file():
            continue
        target = None if path.stem == "common" else path.stem
        data = load_yaml(path)
        seen = set()
        for entry in data.get("settings") or []:
            var = entry.get("var")
            where = f"{path.relative_to(image.path)} {var}"
            if not var or "value" not in entry:
                problems.append(f"{where}: every setting needs var and value")
                continue
            if var in seen:
                problems.append(f"{where}: set twice")
            seen.add(var)
            if var not in known:
                problems.append(f"{where}: {image.role_name} {image.role['version']} has no such variable")
            setting = Setting(var, entry["value"], squash(entry.get("reason")), path.name, str(entry.get("exception") or ""))
            if SECTION_VAR.match(var) and setting.value is False:
                problems.append(f"{where}: switches off a whole CIS section; switch off single controls, each with an exception")
            if setting.disabled_control and not setting.exception:
                problems.append(f"{where}: switches off CIS {setting.disabled_control}, so it needs `exception:` naming its entry in exceptions.yml")
            if setting.exception:
                check_exception(where, setting.exception, target, setting.disabled_control)
            elif not setting.reason:
                problems.append(f"{where}: no reason given")

        services = data.get("firewall_services")
        if services is not None and (not isinstance(services, list) or not all(isinstance(s, str) and s for s in services)):
            problems.append(f"{path.relative_to(image.path)} firewall_services: must list the firewall service names to allow")

        modules = data.get("filesystem_modules")
        if modules is not None:
            where = f"{path.relative_to(image.path)} filesystem_modules"
            keep = modules.get("keep") if isinstance(modules, dict) else None
            entry_id = str(modules.get("exception") or "") if isinstance(modules, dict) else ""
            if not isinstance(keep, list):
                problems.append(f"{where}: needs keep, the list of filesystem modules to leave loadable")
            if not entry_id:
                problems.append(f"{where}: needs exception, the entry in exceptions.yml that records the modules kept")
            else:
                check_exception(where, entry_id, target)
                entry = find_entry(entries, entry_id)
                allowed = allowed_findings(entry, [image.name], target) if entry else None
                if isinstance(keep, list) and sorted(allowed or []) != sorted(map(str, keep)):
                    problems.append(f"{where}: keep {sorted(map(str, keep))} must match {entry_id} findings.allowed {sorted(map(str, allowed or []))}")
    return problems


# Docs


def render_image_readme(image: Image) -> str:
    if image.base:
        return render_role_readme(image)
    spec, role, audit = image.spec, image.role, image.audit
    iso_name = spec["iso"]["urls"][0].rsplit("/", 1)[-1]
    targets = image.targets()
    profile = load_profile(image, targets[0]).tag
    registry = load_registry()
    entries = [e for e in registry if e.active and image_covers(e, image)]

    lines = [
        "<!-- Written by `just docs` from image.yml, hardening/ and ../../exceptions.yml. Edit those, not this file. -->",
        "",
        f"# {image.name}",
        "",
        f"{spec['description']}.",
        "",
    ]
    for note in spec.get("notes") or []:
        lines += [squash(note), ""]
    lines += [
        "## Built from",
        "",
        "Pinned in [`image.yml`](./image.yml).",
        "",
        "| Input | Version | Pinned to |",
        "|---|---|---|",
        f"| Installer ISO | `{iso_name}` | SHA-256 `{spec['iso']['sha256'][:16]}...` |",
        f"| Hardening role | [{image.role_name}]({role['repo']}) `{role['version']}` | commit `{role['commit'][:12]}` |",
        f"| Audit content | [{image.audit_name}]({audit['repo']}) `{audit['branch']}` | commit `{audit['commit'][:12]}` |",
        "",
        f"CIS profile: `{profile}`.",
        "",
        "## Changes to the role's defaults",
        "",
        "From [`hardening/common.yml`](./hardening/common.yml) and each target's file. Everything not listed runs as the role's defaults.",
        "",
        "| Variable | Value | Targets | Reason |",
        "|---|---|---|---|",
    ]
    rows: dict[tuple, dict] = {}
    modules: dict[tuple, list[str]] = {}
    services: dict[tuple, list[str]] = {}
    for target in targets:
        target_profile = load_profile(image, target)
        if target_profile.firewall_services is not None:
            services.setdefault(tuple(target_profile.firewall_services), []).append(target)
        for setting in target_profile.settings:
            key = (setting.var, json.dumps(setting.value), setting.reason, setting.exception)
            rows.setdefault(key, {"setting": setting, "targets": []})["targets"].append(target)
        if target_profile.keep_modules is not None:
            modules.setdefault((tuple(target_profile.keep_modules), target_profile.keep_modules_exception), []).append(target)

    def applies(found: list[str]) -> str:
        return "all" if found == targets else ", ".join(f"`{t}`" for t in found)

    for (var, _, _, _), row in sorted(rows.items(), key=lambda item: natural_key(item[0][0])):
        setting = row["setting"]
        switched = find_entry(registry, setting.exception) if setting.exception else None
        why = f"Switched off: {switched.id}, {cell(switched.title)}." if switched else f"Exception {setting.exception}." if setting.exception else cell(setting.reason)
        lines.append(f"| `{var}` | `{json.dumps(setting.value)}` | {applies(row['targets'])} | {why} |")
    for (keep, entry_id), found in modules.items():
        kept = [f"`{m}`" for m in keep]
        kept_text = " and ".join([", ".join(kept[:-1]), kept[-1]]) if len(kept) > 1 else "".join(kept)
        lines += [
            "",
            "The harden step also blocks every filesystem kernel module the kernel ships, except those mounted, the ones CIS "
            f"counts as standard (ext2, ext3, ext4, xfs and vfat), and the ones this image keeps: {kept_text or 'none'} "
            f"(targets: {applies(found)}; exception {entry_id}).",
        ]
    for allowed, found in services.items():
        lines += [
            "",
            f"The harden step also sets the default firewall zone to allow only {', '.join(f'`{s}`' for s in allowed) or 'nothing'} "
            f"(targets: {applies(found)}).",
        ]
    if image.spec.get("tools"):
        lines += ["", *tools_section(image, "Installed before the harden step, so the lockdown role hardens them with the rest of the system.")]
    lines += ["", *exceptions_section(image, entries)]
    lines += [
        "",
        "## Targets",
        "",
        "| Target | Packer source | Hardening file |",
        "|---|---|---|",
    ]
    for target in targets:
        lines.append(f"| `{target}` | [`{target}.pkr.hcl`](./{target}.pkr.hcl) | [`hardening/{target}.yml`](./hardening/{target}.yml) |")
    lines += ["", f"Build and test it with `just all {image.name} <target>`.", ""]
    return "\n".join(lines)


def cell(text: object) -> str:
    return squash(text).replace("|", "\\|")


def tools_section(image: Image, when: str) -> list[str]:
    catalogue = load_catalogue()
    how = {
        "package": "the base image's signed packages, patched at every build",
        "archive": "release archive, SHA-256 pinned",
        "binary": "release binary, SHA-256 pinned",
        "psmodule": "PowerShell Gallery package, SHA-256 pinned",
        "python": "own Python environment, hash-locked requirements",
        "tenv": "through tenv, HashiCorp's signature checked",
        "directory": "a directory the image makes, owned by root and a group",
        "role": "an Ansible role, pinned to its release and the commit it must resolve to",
    }
    lines = [
        "## Tools",
        "",
        f"From the catalogue in [`tools/tools.yml`](../../tools/tools.yml). {when} The test runs each one as an unprivileged user.",
        "",
        "| Tool | Version | Installed from | What |",
        "|---|---|---|---|",
    ]
    for name in image_tools(image, catalogue):
        tool = catalogue[name]
        version = f"`{tool['version']}`" if "version" in tool else "the distribution's" if tool["method"] == "package" else "none"
        if isinstance(tool.get("with"), dict):
            version += ", with " + " and ".join(f"{p} `{v}`" for p, v in tool["with"].items())
        lines.append(f"| `{name}` | {version} | {how[tool['method']]} | {cell(tool.get('description'))} |")
    return lines


def exceptions_section(image: Image, entries: list[Entry]) -> list[str]:
    inherited = f" They include every exception for its base, `{image.base.name}`." if image.base else ""
    lines = [
        "## Exceptions",
        "",
        "The CIS controls this image does not meet, from the registry in [`exceptions.yml`](../../exceptions.yml)."
        f"{inherited} "
        "The test fails the build on any other audit failure, on an exception whose control now passes, and on one past its review date.",
        "",
        "| ID | Controls | Kind | Risk | Review by | Decision |",
        "|---|---|---|---|---|---|",
    ]
    for entry in entries:
        parts = []
        for name in image.lineage:
            controls = ", ".join(entry.controls.get(name, []))
            for key, scoped in entry.controls.items():
                if key.startswith(f"{name}/"):
                    controls += f"{', ' if controls else ''}{', '.join(scoped)} (`{key.split('/', 1)[1]}` only)"
            if controls:
                parts.append(controls)
        decision = f"**{cell(entry.title)}.** {cell(entry.reason)}"
        if entry.mitigation:
            decision += f" Mitigation: {cell(entry.mitigation)}"
        lines.append(f"| {entry.id} | {'; '.join(parts)} | {entry.kind} | {entry.risk} | {entry.review_by} | {decision} |")
    return lines


def render_role_readme(image: Image) -> str:
    spec, base = image.spec, image.base
    entries = [e for e in load_registry() if e.active and image_covers(e, image)]
    lines = [
        "<!-- Written by `just docs` from image.yml, ../../tools/tools.yml and ../../exceptions.yml. Edit those, not this file. -->",
        "",
        f"# {image.name}",
        "",
        f"{spec['description']}.",
        "",
    ]
    for note in spec.get("notes") or []:
        lines += [squash(note), ""]
    lines += [
        "## Built from",
        "",
        f"The finished [`{base.name}`](../{base.name}) image, so it keeps that image's hardening: "
        f"{image.role_name} `{image.role['version']}`, CIS profile `{load_profile(image, image.targets()[0]).tag}`, "
        f"audited with {image.audit_name} at commit `{image.audit['commit'][:12]}`. "
        "The build boots it as a new VM, patches it, adds the tools below and generalises it again. It does not harden it a second time: "
        "the test audits the result with the same gate, so a tool that weakens the hardening fails the build.",
        "",
        *tools_section(image, "Installed after the base image's hardening, as root, readable by every user."),
        "",
        *exceptions_section(image, entries),
        "",
        "## Targets",
        "",
        "| Target | Packer source |",
        "|---|---|",
    ]
    for target in image.targets():
        lines.append(f"| `{target}` | [`{target}.pkr.hcl`](./{target}.pkr.hcl) |")
    lines += ["", f"Build its base first, then build and test it: `just build {base.name}`, then `just all {image.name}`.", ""]
    return "\n".join(lines)


def cmd_docs(args: argparse.Namespace) -> None:
    stale = []
    for name in image_names():
        image = Image.load(name)
        path = image.path / "README.md"
        text = render_image_readme(image)
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.write_text(text, encoding="utf-8")
    if stale:
        raise Failure("out of date, run `just docs`: " + ", ".join(stale))


# The audit gate


def result_controls(result: dict) -> list[str]:
    """The CIS controls a goss result checks: its CIS_ID metadata, or the number its title starts with."""
    ids = (result.get("meta") or {}).get("CIS_ID")
    if ids:
        return [str(i) for i in (ids if isinstance(ids, list) else [ids])]
    return [(result.get("title") or result.get("resource-id", "?")).split("|", 1)[0].strip()]


def check_text(result: dict) -> str:
    """A goss title without its control number. Titles read "<control> | <check> | <note>", and
    Markdown tables split on "|", so the parts are joined with colons."""
    parts = [squash(part) for part in (result.get("title") or "").split("|")]
    return ": ".join(parts[1:]) or parts[0]


@dataclass
class AuditAnalysis:
    """What the gate makes of one goss report: which controls failed, which exceptions cover them,
    and the problems that fail the gate."""

    results: list[dict]
    summary: dict
    failing: dict[str, list[dict]]
    checked: set[str]
    entries: list[Entry]
    coverage: dict[str, Entry]
    disabled: set[str]
    problems: list[str]
    notes: list[str]
    unexpected: list[str]
    # Controls an entry covers whose findings it does not accept, so the failure counts.
    unaccepted: set[str]


def load_audit_report(path: str, image: Image, target: str) -> dict:
    if not path or not Path(path).is_file():
        raise Failure(f"no audit report at {path!r}: run `just test {image.name} {target}` first")
    return json.loads(Path(path).read_text(encoding="utf-8"))


def analyse_audit(image: Image, target: str, report: dict) -> AuditAnalysis:
    results = report.get("results") or []
    on = today()

    failing: dict[str, list[dict]] = {}
    # Every control the audit ran at least one check for. Some controls have
    # no check in the audit content at all.
    checked: set[str] = set()
    for result in results:
        if result.get("skipped"):
            continue
        for control in result_controls(result):
            checked.add(control)
            if not result.get("successful"):
                failing.setdefault(control, []).append(result)

    entries = [e for e in load_registry() if e.active and image_covers(e, image, target)]
    coverage = {control: entry for entry in entries for control in image_covers(entry, image, target)}
    # Controls switched off in the role are not audited, so they cannot fail.
    disabled = load_profile(image, target).disabled_controls()

    problems = [p for entry in entries for p in entry_problems(entry, on)]
    notes: list[str] = []
    unaccepted: set[str] = set()
    unexpected = sorted((c for c in failing if c not in coverage), key=natural_key)
    for control in unexpected:
        problems.append(f"{control} failed and no exception covers it: fix the image, or record an exception in exceptions.yml")
    for entry in entries:
        for control in image_covers(entry, image, target):
            if control in disabled:
                notes.append(f"{entry.id} covers {control}, which the image switches off in the role, so the audit skips it.")
            elif control not in checked:
                notes.append(f"{entry.id} covers {control}, which {image.audit_name} has no check for.")
            elif control not in failing:
                problems.append(f"{entry.id} covers {control}, which passed: take the control out of the entry, or retire the entry")
            # Titles and role tags mark manual controls inconsistently, so this
            # is a prompt to check the classification, not a failure.
            if entry.kind == "manual" and any("manual" not in (r.get("title") or "").lower() for r in failing.get(control, [])):
                notes.append(f"{entry.id} is a manual exception, but the audit's title for {control} does not say Manual: check it is one.")
        if isinstance(entry.findings, dict) and any(c in checked for c in image_covers(entry, image, target)):
            # goss prints command output as a quoted string, with \" and \n escaped.
            text = "\n".join(r.get("summary-line") or "" for c in image_covers(entry, image, target) for r in failing.get(c, []))
            text = text.replace('\\"', '"').replace("\\n", "\n")
            found = set(re.findall(str(entry.findings.get("pattern")), text))
            allowed = set(allowed_findings(entry, image.lineage, target) or [])
            if found - allowed:
                problems.append(f"{entry.id} accepts {', '.join(sorted(allowed))}, but the audit also found {', '.join(sorted(found - allowed))}")
                unaccepted.update(c for c in image_covers(entry, image, target) if c in failing)
            if allowed - found:
                problems.append(f"{entry.id} accepts {', '.join(sorted(allowed - found))}, which the audit no longer finds: take them out")
    return AuditAnalysis(results, report.get("summary") or {}, failing, checked, entries, coverage, disabled, problems, notes, unexpected, unaccepted)


# How the gate's summary ends, so a published page can tell whether it passed (results_record).
GATE_PASSED = "Every failed check is covered by an exception, and every exception is current and still needed."
GATE_FAILED = "**The gate failed"


def cmd_gate(args: argparse.Namespace) -> None:
    """Fail unless every failing audit check is covered by an active, current exception."""
    image = Image.load(args.image)
    analysis = analyse_audit(image, args.target, load_audit_report(args.report, image, args.target))
    results, summary, failing = analysis.results, analysis.summary, analysis.failing
    problems, notes, coverage = analysis.problems, analysis.notes, analysis.coverage

    lines = [
        f"## Audit: {image.name} ({args.target})",
        "",
        f"{image.audit_name} at `{image.audit['commit'][:12]}`, against the image as built.",
        "",
        "| Checks | Passed | Failed | Skipped |",
        "|---:|---:|---:|---:|",
        "| {0} | {1} | {2} | {3} |".format(
            summary.get("test-count", len(results)),
            summary.get("test-count", len(results)) - summary.get("failed-count", 0) - summary.get("skipped-count", 0),
            summary.get("failed-count", 0),
            summary.get("skipped-count", 0),
        ),
        "",
    ]
    if failing:
        lines += ["| Control | Check | Failed | Exception |", "|---|---|---:|---|"]
        for control in sorted(failing, key=natural_key):
            entry = coverage.get(control)
            status = f"{entry.id}, {entry.kind}, {entry.risk} risk, review by {entry.review_by}: {entry.title}" if entry else "**None**"
            lines.append(f"| {control} | {check_text(failing[control][0])} | {len(failing[control])} | {status} |")
        lines.append("")
    for warning in due_soon(analysis.entries, today()):
        lines += [f"Warning: {warning}.", ""]
    if notes:
        lines += ["Notes:", "", *(f"- {n}" for n in notes), ""]
    if problems:
        lines += [f"{GATE_FAILED} with {len(problems)} problem(s):**", "", *(f"- {p}" for p in problems), ""]
    else:
        lines += [GATE_PASSED, ""]

    text = "\n".join(lines)
    Path(args.summary).write_text(text, encoding="utf-8")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as handle:
            handle.write(text + "\n")
    print(text)

    if problems:
        for control in analysis.unexpected:
            for result in failing[control]:
                print(f"FAILED {result.get('title')}: {(result.get('summary-line') or '').strip()}", file=sys.stderr)
        raise Failure(f"audit gate: {len(problems)} problem(s), listed above")


# Test results in the format of libre_devops.test_results_report (its
# files/schemas/test-results.schema.json), so the CIS audit and the CIS score
# are reported as the tools' tests are: HTML, Markdown, JSON and JUnit.
RESULTS_SCHEMA = "libre_devops.test_results/v1"
AUDIT_SUITE = "cis_audit"
# The sections of both benchmarks the images follow (RHEL 9 v2.0.0, Ubuntu 24.04 v1.0.0).
CIS_SECTIONS = {
    "1": "1 Initial Setup",
    "2": "2 Services",
    "3": "3 Network",
    "4": "4 Host Based Firewall",
    "5": "5 Access Control",
    "6": "6 Logging and Auditing",
    "7": "7 System Maintenance",
}
CHECK_ID_UNSAFE = re.compile(r"[^A-Za-z0-9_.-]")


def cis_section(control: str) -> str:
    first = control.split(".", 1)[0]
    return CIS_SECTIONS.get(first, f"Section {first}" if first.isdigit() else "Other")


def goss_time(value: object) -> str | None:
    """goss's nanosecond timestamps as ISO 8601 to the second, in UTC."""
    match = re.match(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)", str(value or ""))
    return f"{match.group(1)}Z" if match else None


# The report role keeps 64 KiB of a check's output in its JSON; a goss check that lists every
# unowned file can print megabytes.
OUTPUT_LIMIT = 64 * 1024


def evidence(text: str) -> str:
    if len(text) <= OUTPUT_LIMIT:
        return text
    return text[:OUTPUT_LIMIT] + f"\n[{len(text) - OUTPUT_LIMIT} more characters in the goss report]"


def control_name(control: str, results: list[dict]) -> str:
    """A control's title from its goss checks. Titles read "<control> | <title> | <note>", and a
    check of two controls names each on a line of its own."""
    for result in results:
        for line in (result.get("title") or "").splitlines():
            parts = [squash(part) for part in line.split("|")]
            if control in parts[:-1]:
                return parts[parts.index(control) + 1]
    # Some checks have no title: name what they look at.
    first = results[0]
    looks_at = squash(f"{first.get('resource-type') or ''} {first.get('resource-id') or ''}")
    return f"CIS {control}: {looks_at}" if looks_at else f"CIS {control}"


def audit_results(image: Image, target: str, report: dict) -> dict:
    """The lockdown audit as one suite of checks, one per CIS control, and the exception registry's
    entries as the report's waivers, so the report's verdict agrees with the gate's: a failure no
    entry covers counts, and an entry whose control passed is listed as unused. The gate stays the
    judge, as it also checks each entry's review date and accepted findings."""
    analysis = analyse_audit(image, target, report)
    by_control: dict[str, list[dict]] = {}
    for result in analysis.results:
        # goss's own entries, such as the benchmark's metadata, are not CIS controls.
        for control in filter(CONTROL.fullmatch, result_controls(result)):
            by_control.setdefault(control, []).append(result)

    checks = []
    for control, results in by_control.items():
        ran = [r for r in results if not r.get("skipped")]
        failed = [r for r in ran if not r.get("successful")]
        check = {
            "id": CHECK_ID_UNSAFE.sub("_", control),
            "name": control_name(control, results),
            "severity": "medium",
            "category": cis_section(control),
        }
        if not ran:
            check |= {"status": "skipped", "detail": f"The audit skipped its {len(results)} check(s) for this control"}
        elif failed:
            check |= {
                "status": "failed",
                "detail": f"{len(failed)} of {len(ran)} check(s) failed: {check_text(failed[0])}",
                "output": evidence("\n".join(squash(r.get("summary-line")) for r in failed)),
            }
        else:
            check |= {"status": "passed", "detail": f"{len(ran)} check(s) passed"}
        checks.append(check)
    # A control the image switches off has no results: say so rather than leave it out.
    for control in analysis.disabled - set(by_control):
        entry = analysis.coverage.get(control)
        why = f" under {entry.id}: {entry.title}" if entry else ""
        checks.append({
            "id": CHECK_ID_UNSAFE.sub("_", control),
            "name": f"CIS {control}",
            "status": "skipped",
            "severity": "medium",
            "category": cis_section(control),
            "detail": f"Switched off in the hardening profile{why}, so the audit does not check it",
        })
    checks.sort(key=lambda c: natural_key(c["id"]))

    waivers = []
    for entry in analysis.entries:
        for control in image_covers(entry, image, target):
            # A skipped check cannot be waived, a control the audit has no check for has nothing to
            # waive, and a failure outside what the entry accepts counts.
            if control in analysis.disabled or control not in analysis.checked or control in analysis.unaccepted:
                continue
            waiver = {
                "check": CHECK_ID_UNSAFE.sub("_", control),
                "suite": AUDIT_SUITE,
                "reason": f"{entry.title} ({entry.kind}, {entry.risk} risk)",
                "reference": entry.id,
            }
            if entry.review_by:
                waiver["expires"] = entry.review_by.isoformat()
            waivers.append(waiver)

    meta = next((r.get("meta") for r in analysis.results if (r.get("meta") or {}).get("benchmark_version")), {}) or {}
    times = [t for r in analysis.results for t in (goss_time(r.get("start-time")), goss_time(r.get("end-time"))) if t]
    suite = {
        "schema": RESULTS_SCHEMA,
        "suite": AUDIT_SUITE,
        "name": f"CIS audit ({image.audit_name})",
        "properties": {
            "audit": f"{image.audit_name} {image.audit['commit'][:12]}",
            "benchmark": " ".join(str(meta[k]) for k in ("benchmark_type", "benchmark_os", "benchmark_version") if meta.get(k)) or image.audit_name,
            "goss checks": str(analysis.summary.get("summary-line") or len(analysis.results)),
            "exceptions": "exceptions.yml, as waivers: the gate also checks review dates and accepted findings",
        },
        "checks": checks,
    }
    if times:
        suite["started"], suite["finished"] = min(times), max(times)
    return {"suite": suite, "waivers": waivers}


def cmd_audit_results(args: argparse.Namespace) -> None:
    """Write the lockdown audit in the report role's format, with the exceptions as waivers."""
    image = Image.load(args.image)
    data = audit_results(image, args.target, load_audit_report(args.report, image, args.target))
    Path(args.output).write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")


# The independent CIS score (docs/score.md): OpenSCAP with ComplianceAsCode's SCAP Security Guide.
XCCDF = "{http://checklists.nist.gov/xccdf/1.2}"
SSG_RULE_PREFIX = "xccdf_org.ssgproject.content_rule_"
SSG_PROFILE_PREFIX = "xccdf_org.ssgproject.content_profile_"
# OpenSCAP's rule results in the report's terms; notselected is left out.
OSCAP_STATUS = {
    "pass": ("passed", "Passed"),
    "fixed": ("passed", "Fixed"),
    "fail": ("failed", "Failed"),
    "error": ("error", "OpenSCAP could not evaluate the rule"),
    "unknown": ("error", "OpenSCAP could not decide the result"),
    "notapplicable": ("skipped", "Not applicable to this system"),
    "notchecked": ("skipped", "Not checked: the rule has no automated check"),
    "informational": ("skipped", "Informational: the rule has no pass or fail"),
}
SSG_SEVERITY = {"high": "high", "medium": "medium", "low": "low"}


def rule_outcomes(path: Path) -> dict[str, str]:
    """Each rule's result in an OpenSCAP results file."""
    return {
        result.get("idref", ""): (result.findtext(f"{XCCDF}result") or "").strip()
        for result in ET.parse(path).getroot().iter(f"{XCCDF}rule-result")
    }


def score_results(path: Path, suite: str, min_percent: float | None, beside: Path | None = None) -> dict:
    """One OpenSCAP results file (oscap xccdf eval --results) as a suite: a check for the score,
    then one per rule. The score is raw, passed / (passed + failed), so a rule with an exception in
    the registry still counts as failed. With min_percent the score check fails below it, at
    critical severity, which the score's report alone counts; the rules report at SSG's severities.
    With beside, another profile's results (Level 1 beside Level 2), a rule with the same result
    there is listed only there, though this score still counts it."""
    root = ET.parse(path).getroot()
    shown_beside = rule_outcomes(beside) if beside else {}
    rules: dict[str, ET.Element] = {rule.get("id", ""): rule for rule in root.iter(f"{XCCDF}Rule")}
    tests = list(root.iter(f"{XCCDF}TestResult"))
    if len(tests) != 1:
        raise Failure(f"{path}: expected one TestResult, found {len(tests)}")
    test = tests[0]
    profile_el = test.find(f"{XCCDF}profile")
    profile = (profile_el.get("idref") if profile_el is not None else "") or ""
    profile_title = next(
        ((p.findtext(f"{XCCDF}title") or "").strip() for p in root.iter(f"{XCCDF}Profile") if p.get("id") == profile),
        profile.removeprefix(SSG_PROFILE_PREFIX),
    )

    checks = []
    counts = {"passed": 0, "failed": 0}
    for result in test.iter(f"{XCCDF}rule-result"):
        outcome = (result.findtext(f"{XCCDF}result") or "").strip()
        if outcome not in OSCAP_STATUS:
            continue
        status, detail = OSCAP_STATUS[outcome]
        if status in counts:
            counts[status] += 1
        idref = result.get("idref", "")
        if shown_beside.get(idref) == outcome:
            continue
        rule = rules.get(idref)
        title = squash(rule.findtext(f"{XCCDF}title")) if rule is not None else ""
        cis = sorted(
            {
                part.strip()
                for ref in (rule.iter(f"{XCCDF}reference") if rule is not None else [])
                # The benchmark's own numbers, not the CIS Controls (cisecurity.org/controls/).
                if "cisecurity.org/benchmark/" in (ref.get("href") or "")
                for part in (ref.text or "").split(",")
                if part.strip()
            },
            key=natural_key,
        )
        check = {
            "id": CHECK_ID_UNSAFE.sub("_", idref.removeprefix(SSG_RULE_PREFIX)),
            "name": title or idref.removeprefix(SSG_RULE_PREFIX),
            "status": status,
            "severity": SSG_SEVERITY.get(result.get("severity") or (rule.get("severity") if rule is not None else ""), "info"),
            "category": cis_section(cis[0]) if cis else "Other",
            "detail": f"CIS {', '.join(cis)}: {detail}" if cis else detail,
        }
        checks.append(check)

    ran = counts["passed"] + counts["failed"]
    percent = round(100 * counts["passed"] / ran, 1) if ran else 0.0
    score = {
        "id": "score",
        "severity": "critical" if min_percent is not None else "info",
        "category": "Score",
        "detail": f"{counts['passed']} of {ran} rules passed: {percent}%, counting rules with an exception as failed",
        "metrics": {"score_percent": percent, "rules_passed": counts["passed"], "rules_failed": counts["failed"]},
    }
    if min_percent is not None:
        score |= {
            "name": f"The image scores at least {min_percent:g}% against {profile_title}",
            "status": "passed" if ran and percent >= min_percent else "failed",
            "expected": f"At least {min_percent:g}%",
            "actual": f"{percent}%",
        }
    else:
        score |= {"name": f"The image's score against {profile_title}, reported and not gated", "status": "passed"}

    data = {
        "schema": RESULTS_SCHEMA,
        "suite": suite,
        "name": f"{profile_title} (OpenSCAP)",
        "properties": {
            "profile": profile.removeprefix(SSG_PROFILE_PREFIX),
            "content": f"SCAP Security Guide {squash(root.findtext(f'{XCCDF}version'))}",
            "score": f"{percent}%, passed / (passed + failed)",
        },
        "checks": [score, *checks],
    }
    if beside:
        data["properties"]["rules listed"] = "those the other profile's suite does not list with the same result; the score counts every rule"
    for key, attribute in (("started", "start-time"), ("finished", "end-time")):
        stamp = test.get(attribute)
        if stamp:
            data[key] = stamp if stamp.endswith("Z") or "+" in stamp else f"{stamp}Z"
    return data


def cmd_score_results(args: argparse.Namespace) -> None:
    """Write one OpenSCAP results file in the report role's format, with its score."""
    data = score_results(Path(args.results), args.suite, args.min_percent, Path(args.beside) if args.beside else None)
    Path(args.output).write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")


def ssg_pin() -> dict:
    return load_yaml(ROOT / "versions.yml")["score"]


def ssg_url(version: str) -> str:
    return f"https://github.com/ComplianceAsCode/content/releases/download/v{version}/scap-security-guide-{version}.zip"


def fetch_ssg() -> Path:
    """Download the pinned SCAP Security Guide on the build host, with retries, check it against
    its pinned SHA-256, and unpack the datastreams the test VMs need. Returns their directory, with
    content.json describing them for the test."""
    pin = ssg_pin()
    version, checksum = str(pin["ssg"]), str(pin["ssg_sha256"])
    products = {str(k): v for k, v in (pin.get("products") or {}).items()}
    dest = CACHE / "ssg" / version
    marker = dest / ".pinned"
    if marker.is_file() and marker.read_text().strip() == checksum and all((dest / f"ssg-{p['product']}-ds.xml").is_file() for p in products.values()):
        return dest
    shutil.rmtree(dest, ignore_errors=True)
    dest.mkdir(parents=True)
    with tempfile.TemporaryDirectory() as tmp:
        archive = Path(tmp) / "ssg.zip"
        download(ssg_url(version), archive)
        actual = hashlib.sha256(archive.read_bytes()).hexdigest()
        if actual != checksum:
            raise Failure(f"scap-security-guide-{version}.zip: SHA-256 {actual} does not match the pinned {checksum}")
        with zipfile.ZipFile(archive) as bundle:
            for spec in products.values():
                name = f"scap-security-guide-{version}/ssg-{spec['product']}-ds.xml"
                with bundle.open(name) as source, (dest / Path(name).name).open("wb") as target:
                    shutil.copyfileobj(source, target)
    (dest / "content.json").write_text(json.dumps({"version": version, "products": products}, indent=1) + "\n", encoding="utf-8")
    marker.write_text(checksum + "\n")
    print(f"Fetched SCAP Security Guide {version} (SHA-256 checked against the pin)", file=sys.stderr)
    return dest


def cmd_score_content(_: argparse.Namespace) -> None:
    print(fetch_ssg())


def ssg_current() -> bool:
    """Whether the pinned SHA-256 is GitHub's digest of the pinned version's archive, which a bump
    of the version alone breaks, without downloading the archive."""
    pin = ssg_pin()
    version = str(pin["ssg"])
    release = github_api(f"repos/ComplianceAsCode/content/releases/tags/v{version}")
    recorded = next((a.get("digest") for a in release.get("assets") or [] if a.get("name") == f"scap-security-guide-{version}.zip"), None)
    return recorded == f"sha256:{pin['ssg_sha256']}"


def pin_ssg() -> None:
    """Pin the SCAP Security Guide in versions.yml to its archive's SHA-256, once it matches the
    release's own SHA-512 file and GitHub's digest."""
    path = ROOT / "versions.yml"
    version = str(ssg_pin()["ssg"])
    url = ssg_url(version)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        download(url, work / "ssg.zip")
        download(url + ".sha512", work / "ssg.zip.sha512")
        data = (work / "ssg.zip").read_bytes()
        listed = (work / "ssg.zip.sha512").read_text(encoding="utf-8").split()
        if not listed or listed[0].lower() != hashlib.sha512(data).hexdigest():
            raise Failure(f"scap-security-guide-{version}.zip does not match its release's SHA-512 file")
        digest = hashlib.sha256(data).hexdigest()
    release = github_api(f"repos/ComplianceAsCode/content/releases/tags/v{version}")
    recorded = next((a.get("digest") for a in release.get("assets") or [] if a.get("name") == f"scap-security-guide-{version}.zip"), None)
    if recorded != f"sha256:{digest}":
        raise Failure(f"scap-security-guide-{version}.zip has SHA-256 {digest}, but GitHub recorded {recorded}")
    text = path.read_text(encoding="utf-8")
    updated, count = re.subn(r"^(  ssg_sha256: )\S*$", lambda m: m.group(1) + digest, text, count=1, flags=re.MULTILINE)
    if count != 1:
        raise Failure("versions.yml score has no ssg_sha256 line to update")
    path.write_text(updated, encoding="utf-8")
    print(f"SCAP Security Guide {version}: pinned to SHA-256 {digest[:16]}... (matches its SHA-512 file and GitHub's digest)", file=sys.stderr)


# The latest results of each image's pipeline on main, which CI commits to a branch of their own
# (scripts/publish.sh): a page for each image and target with its reports' Markdown, a shields.io
# badge for each CIS score, which the README shows, and an index of every image. Built from what a
# test leaves in output/<image>/<target>/.
SCORE_LEVEL = re.compile(r"level(\d)(_server)?")


def read_json(path: Path) -> dict | None:
    """A JSON file's content, or None when there is no such file."""
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def report_outcome(path: Path) -> dict | None:
    """A report's verdict and counts, from the report role's test-results.json."""
    report = read_json(path)
    if report is None:
        return None
    summary = report.get("summary") or {}
    counts = {key: summary.get(key, 0) for key in ("passed", "failed", "error", "warning", "waived", "skipped")}
    return {"verdict": report.get("verdict"), "title": report.get("title"), **counts}


def results_record(out: Path, image: str, target: str) -> dict | None:
    """What a test of an image found, for its published page: each CIS score, the audit gate's
    verdict and the tools' tests. None when the test stopped before the score."""
    scores = []
    for path in sorted((out / "score").glob("*.json")):
        suite = read_json(path)
        checks = suite.get("checks") or []
        if suite.get("schema") != RESULTS_SCHEMA or not checks or checks[0].get("id") != "score":
            continue
        score, level = checks[0], SCORE_LEVEL.search(suite["suite"])
        scores.append(
            {
                "suite": suite["suite"],
                "level": f"Level {level.group(1)}{' Server' if level.group(2) else ''}" if level else suite["suite"],
                "benchmark": suite.get("name", suite["suite"]).removesuffix(" (OpenSCAP)"),
                "percent": score["metrics"]["score_percent"],
                "passed": score["metrics"]["rules_passed"],
                "failed": score["metrics"]["rules_failed"],
                "gated": score.get("severity") == "critical",
                "bar": score.get("expected"),
                "status": score["status"],
            }
        )
    report = read_json(out / "score" / "report" / "test-results.json")
    if not scores or report is None:
        return None
    properties = report.get("properties") or {}
    summary = out / "audit" / "summary.md"
    audit = report_outcome(out / "audit" / "report" / "test-results.json")
    if summary.is_file():
        text = summary.read_text(encoding="utf-8")
        gate = "passed" if GATE_PASSED in text else "failed" if GATE_FAILED in text else None
        audit = {**(audit or {}), "gate": gate}
    return {
        "image": image,
        "target": target,
        "commit": properties.get("commit"),
        "run": properties.get("run"),
        "measured": report.get("generated"),
        "content": properties.get("content"),
        "scores": scores,
        "audit": audit,
        "tests": report_outcome(out / "tests" / "test-results.json"),
    }


def score_badge(score: dict) -> dict:
    """A shields.io endpoint badge for a score: green at or over its bar, red under it, and blue
    when it is only reported."""
    colour = ("brightgreen" if score["status"] == "passed" else "red") if score["gated"] else "blue"
    return {"schemaVersion": 1, "label": f"CIS {score['level']}", "message": f"{score['percent']:.1f}%", "color": colour}


def badge_name(score: dict) -> str:
    """The badge's file name, such as level1.json, which the README's badge URLs name."""
    level = SCORE_LEVEL.search(score["suite"])
    return f"level{level.group(1)}.json" if level else f"{score['suite']}.json"


def measured_text(value: str | None, with_time: bool = True) -> str:
    """A report's time as a date (and time) to read, such as 30 November 2026, 17:28 UTC."""
    if not value:
        return "unknown"
    moment = datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    return f"{moment.day} {moment:%B %Y}" + (f", {moment:%H:%M} UTC" if with_time else "")


def commit_text(record: dict, repository: str | None) -> str:
    """The commit a record was tested at, linked when it is a plain commit in a known repository."""
    commit = record.get("commit") or "unknown"
    if repository and re.fullmatch(r"[0-9a-f]{7,40}", commit):
        return f"[`{commit}`]({repository}/commit/{commit})"
    return f"`{commit}`"


def verdict_text(outcome: dict | None, key: str = "verdict") -> str:
    if not outcome or not outcome.get(key):
        return "Not run"
    return outcome[key].capitalize()


def score_text(score: dict) -> str:
    text = f"**{score['percent']:.1f}%** ({score['passed']} of {score['passed'] + score['failed']} rules)"
    if not score["gated"]:
        return f"{text}, reported only"
    bar = (score["bar"] or "its bar").replace("At least", "at least")
    return f"{text}, {bar} needed: {score['status']}"


def results_page(record: dict, out: Path, repository: str | None = None) -> dict[str, str]:
    """The files published for an image and target: its page (README.md), the reports' Markdown,
    its record and a badge for each score."""
    image, target = record["image"], record["target"]
    run = f" in [this run]({record['run']}), whose artifact keeps the HTML pages, JSON and JUnit for 90 days" if record.get("run") else ""
    lines = [
        f"# {image} ({target})",
        "",
        f"The latest results from this image's pipeline on `main`, which CI publishes after each run. "
        f"Measured on {measured_text(record.get('measured'))}, from commit {commit_text(record, repository)}{run}.",
        "",
        "| Result | Outcome |",
        "|---|---|",
        *(f"| CIS {score['level']} score | {score_text(score)} |" for score in record["scores"]),
        f"| CIS audit gate | {verdict_text(record.get('audit'), 'gate')} |",
    ]
    tests = record.get("tests")
    if tests:
        counts = f"{tests['passed']} passed, {tests['failed'] + tests['error']} failed, {tests['skipped']} skipped"
        lines.append(f"| Tools' tests | {verdict_text(tests)}: {counts} |")
    how = f" ([how the score works]({repository}/blob/main/docs/score.md))" if repository else ""
    # Each level's profile names the same benchmark: CIS AlmaLinux OS 9 Benchmark for Level 1 - Server.
    benchmarks = " and ".join(dict.fromkeys(re.sub(r"\s+for Level\b.*$", "", s["benchmark"]) for s in record["scores"]))
    lines += [
        "",
        f"The scores are OpenSCAP's, with {record.get('content') or 'the SCAP Security Guide'}, against the {benchmarks}: "
        f"the rules passed out of those passed and failed, counting a rule with an exception as failed{how}.",
        "",
        "- [The CIS score's report](score.md)",
    ]
    files = {"score.md": (out / "score" / "report" / "test-results.md").read_text(encoding="utf-8")}
    audit_parts = [path for path in (out / "audit" / "summary.md", out / "audit" / "report" / "test-results.md") if path.is_file()]
    if audit_parts:
        files["audit.md"] = "\n\n".join(path.read_text(encoding="utf-8").strip() for path in audit_parts) + "\n"
        lines.append("- [The CIS audit](audit.md): the gate's summary, then the report")
    if (out / "tests" / "test-results.md").is_file():
        files["tests.md"] = (out / "tests" / "test-results.md").read_text(encoding="utf-8")
        lines.append("- [The tools' tests](tests.md)")
    files["README.md"] = "\n".join(lines) + "\n"
    files["results.json"] = json.dumps(record, indent=2) + "\n"
    for score in record["scores"]:
        files[badge_name(score)] = json.dumps(score_badge(score)) + "\n"
    return files


def results_index(records: list[dict], repository: str | None = None) -> str:
    """The results branch's front page: a row for each image and target."""
    levels = sorted({score["level"] for record in records for score in record["scores"]})
    script = f"[`scripts/publish.sh`]({repository}/blob/main/scripts/publish.sh)" if repository else "`scripts/publish.sh`"
    lines = [
        "# Test results",
        "",
        f"The latest results of each image's pipeline on `main`, which CI commits here with {script} after every run "
        "that gets as far as the CIS score. Nothing here is edited by hand. Each image's page has its reports, and each "
        "run's artifact keeps the HTML pages, JSON and JUnit for 90 days.",
        "",
    ]
    if not records:
        return "\n".join([*lines, "No results yet.", ""])
    lines += [
        "| Image | Target | " + " | ".join(f"CIS {level}" for level in levels) + " | CIS audit gate | Tools' tests | Measured | Commit |",
        "|---|---|" + "---:|" * len(levels) + "---|---|---|---|",
    ]
    for record in sorted(records, key=lambda r: (r["image"], r["target"])):
        scores = {score["level"]: score for score in record["scores"]}
        cells = []
        for level in levels:
            score = scores.get(level)
            if score is None:
                cells.append("")
            elif score["gated"] and score["status"] != "passed":
                cells.append(f"**{score['percent']:.1f}%, under the bar**")
            else:
                cells.append(f"{score['percent']:.1f}%")
        tests = verdict_text(record["tests"]) if record.get("tests") else ""
        lines.append(
            f"| [{record['image']}]({record['image']}/{record['target']}) | {record['target']} | " + " | ".join(cells) + " | "
            f"{verdict_text(record.get('audit'), 'gate')} | {tests} | {measured_text(record.get('measured'), with_time=False)} | "
            f"{commit_text(record, repository)} |"
        )
    return "\n".join([*lines, ""])


def cmd_results_page(args: argparse.Namespace) -> None:
    out = ROOT / "output" / args.image / args.target
    record = results_record(out, args.image, args.target)
    if record is None:
        print(f"images.py: {out} has no CIS score, so there is nothing to publish", file=sys.stderr)
        return
    folder = Path(args.output) / args.image / args.target
    folder.mkdir(parents=True, exist_ok=True)
    for name, text in results_page(record, out, args.repository).items():
        (folder / name).write_text(text, encoding="utf-8")


def cmd_results_index(args: argparse.Namespace) -> None:
    root = Path(args.directory)
    records = [json.loads(path.read_text(encoding="utf-8")) for path in sorted(root.glob("*/*/results.json"))]
    (root / "README.md").write_text(results_index(records, args.repository), encoding="utf-8")


def cmd_exceptions(_: argparse.Namespace) -> None:
    """List the registry, soonest review first."""
    on = today()
    entries = sorted(load_registry(), key=lambda e: (not e.active, e.review_by or date.max, natural_key(e.id)))
    print(f"{'ID':<7} {'Status':<8} {'Kind':<14} {'Risk':<6} {'Review by':<10} {'Days':>5}  Covers / title")
    for e in entries:
        days = (e.review_by - on).days if e.review_by else ""
        covers = "; ".join(f"{k}: {', '.join(v)}" for k, v in e.controls.items())
        print(f"{e.id:<7} {e.status:<8} {e.kind:<14} {e.risk:<6} {str(e.review_by):<10} {days:>5}  {covers}")
        print(f"{'':<57}{e.title}")


def natural_key(control: str) -> list:
    return [int(part) if part.isdigit() else part for part in re.split(r"(\d+)", control)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("list", help="list the images").set_defaults(func=cmd_list)

    sub = commands.add_parser("targets", help="list an image's targets (its Packer source types)")
    sub.add_argument("image")
    sub.set_defaults(func=cmd_targets)

    sub = commands.add_parser("audit-archive", help="print the path of an image's fetched audit content")
    sub.add_argument("image")
    sub.set_defaults(func=cmd_audit_archive)

    sub = commands.add_parser("audit-binary", help="print the path of the goss binary fetched for an image's lockdown role")
    sub.add_argument("image")
    sub.set_defaults(func=cmd_audit_binary)

    sub = commands.add_parser("tools", help="install the pinned Packer and gitleaks into .tools/bin, checking each download")
    sub.add_argument("tools", nargs="*", choices=["packer", "gitleaks"], metavar="tool")
    sub.set_defaults(func=cmd_tools)

    sub = commands.add_parser("deps", help="fetch the pinned hardening role and audit content")
    sub.add_argument("images", nargs="*")
    sub.set_defaults(func=cmd_deps)

    sub = commands.add_parser("pin-audit", help="pin audit content to the commit that matches the role release")
    sub.add_argument("images", nargs="*")
    sub.set_defaults(func=cmd_pin_audit)

    sub = commands.add_parser("pin-tools", help="pin each archive tool's SHA-256 and lock each python tool's requirements")
    sub.add_argument("tools", nargs="*")
    sub.add_argument("--force", action="store_true", help="pin again even where the pin is for the current version")
    sub.set_defaults(func=cmd_pin_tools)

    sub = commands.add_parser("render", help="write the hardening vars, tool list, Packer variables and image record")
    sub.add_argument("image")
    sub.add_argument("target")
    sub.add_argument("--workdir", required=True, help="where to write the rendered files")
    sub.add_argument("--output", default="", help="the Packer output directory")
    sub.add_argument("--ssh-key", help="the build's private key; omit to render the hardening vars and tool list only")
    sub.add_argument("--placeholder-base", action="store_true", help="for packer validate: allow a role image's base to be unbuilt")
    sub.set_defaults(func=cmd_render)

    sub = commands.add_parser("azure-vars", help="write the Azure gallery stage's image definitions as Terraform variables")
    sub.add_argument("images", nargs="*", help="the images to define (default: every image with an azure-arm source)")
    sub.add_argument("--output", required=True, help="the .tfvars.json file to write")
    sub.add_argument("--run-id", required=True, help="the run's id, in every name it makes: letters and digits")
    sub.set_defaults(func=cmd_azure_vars)

    sub = commands.add_parser("pin-azure", help="pin each golden image's Marketplace base to its newest version")
    sub.add_argument("images", nargs="*")
    sub.set_defaults(func=cmd_pin_azure)

    sub = commands.add_parser("azure-smoke-vars", help="write the Azure smoke test stage's Terraform variables for an image")
    sub.add_argument("image")
    sub.add_argument("--run-id", required=True)
    sub.add_argument("--output", required=True, help="the .tfvars.json file to write")
    sub.set_defaults(func=cmd_azure_smoke_vars)

    sub = commands.add_parser("azure-names", help="print a name an Azure run makes, such as its resource group's")
    sub.add_argument("--run-id", required=True)
    sub.add_argument("--name", required=True, choices=["resource_group_name", "gallery_name"])
    sub.set_defaults(func=cmd_azure_names)

    sub = commands.add_parser("validate", help="check image definitions, hardening profiles and the exception registry")
    sub.add_argument("images", nargs="*")
    sub.set_defaults(func=cmd_validate)

    sub = commands.add_parser("docs", help="write each image's README from image.yml, hardening/ and exceptions.yml")
    sub.add_argument("--check", action="store_true", help="fail if a README is out of date instead of writing it")
    sub.set_defaults(func=cmd_docs)

    commands.add_parser("exceptions", help="list the exception registry, soonest review first").set_defaults(func=cmd_exceptions)

    sub = commands.add_parser("gate", help="fail unless every failing audit check is covered by a current exception")
    sub.add_argument("image")
    sub.add_argument("target")
    sub.add_argument("report", help="the goss JSON report")
    sub.add_argument("--summary", required=True, help="where to write the Markdown summary")
    sub.set_defaults(func=cmd_gate)

    sub = commands.add_parser("audit-results", help="write the audit as test results for the report role, with the exceptions as waivers")
    sub.add_argument("image")
    sub.add_argument("target")
    sub.add_argument("report", help="the goss JSON report")
    sub.add_argument("--output", required=True, help="the JSON file to write: {suite, waivers}")
    sub.set_defaults(func=cmd_audit_results)

    sub = commands.add_parser("score-results", help="write an OpenSCAP results file as test results for the report role, with its score")
    sub.add_argument("results", help="the XCCDF results file (oscap xccdf eval --results)")
    sub.add_argument("--suite", required=True, help="the suite's id, such as cis_level1_server")
    sub.add_argument("--min-percent", type=float, help="the score below which the score check fails; omit to report it only")
    sub.add_argument("--beside", help="another profile's results file: list a rule only there when its result is the same")
    sub.add_argument("--output", required=True, help="the JSON file to write")
    sub.set_defaults(func=cmd_score_results)

    commands.add_parser("score-content", help="fetch the pinned SCAP Security Guide and print the directory of its datastreams").set_defaults(func=cmd_score_content)

    sub = commands.add_parser("results-page", help="write an image's published results page, reports and score badges from its last test")
    sub.add_argument("image")
    sub.add_argument("target", nargs="?", default="qemu")
    sub.add_argument("--output", required=True, help="the directory to write <image>/<target>/ into")
    sub.add_argument("--repository", help="the repository's web address, to link the commit and the docs")
    sub.set_defaults(func=cmd_results_page)

    sub = commands.add_parser("results-index", help="write the results branch's index from every <image>/<target>/results.json in a directory")
    sub.add_argument("directory")
    sub.add_argument("--repository", help="the repository's web address, to link the commits")
    sub.set_defaults(func=cmd_results_index)

    args = parser.parse_args()
    try:
        args.func(args)
    except Failure as error:
        print(f"images.py: {error}", file=sys.stderr)
        return 1
    except subprocess.CalledProcessError as error:
        print(f"images.py: {' '.join(map(str, error.cmd))} failed\n{error.stderr or ''}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
