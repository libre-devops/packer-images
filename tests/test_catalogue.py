"""The tool catalogue (tools/tools.yml): what validation accepts and refuses, and what the playbooks
are given for each method."""

import copy

import images
import pytest


def problems_for(catalogue: dict, name: str) -> list[str]:
    return [p.split(": ", 1)[1] for p in images.catalogue_problems(catalogue) if p.startswith(f"tools/tools.yml {name}:")]


def test_the_catalogue_as_committed_is_valid(catalogue):
    assert images.catalogue_problems(catalogue) == []


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        (lambda t: t.update(commit="befbde8"), "commit must be the full commit the tag points at"),
        (lambda t: t.update(repo="git@github.com:libre-devops/x.git"), "repo must be the role's GitHub repository"),
        (lambda t: t.update(vars=["mde_linux_onboard"]), "vars must map each of the role's variables to its value"),
        (lambda t: t["tests"].update(commit="d887110"), "tests.commit must be the full commit the tag points at"),
        (lambda t: t.pop("version"), "a role tool needs a pinned version"),
    ],
)
def test_a_role_entry_is_refused_when_its_pin_is_incomplete(catalogue, change, expected):
    broken = copy.deepcopy(catalogue)
    change(broken["mde-linux"])
    assert any(expected in p for p in problems_for(broken, "mde-linux")), problems_for(broken, "mde-linux")


def test_only_a_role_tool_may_have_tests(catalogue):
    broken = copy.deepcopy(catalogue)
    broken["podman"]["tests"] = {"repo": "https://github.com/libre-devops/x", "version": "1.0.0", "commit": "0" * 40}
    assert "only a role tool has tests (a role to test it with)" in problems_for(broken, "podman")


def test_a_role_renders_its_own_version_apart_from_the_software(catalogue):
    """The test checks a tool's version in its check's output; a role's version is the role's, not
    the software's, so it must not be rendered as the version (found on 29 November 2026)."""
    rendered = images.render_tool("mde-linux", catalogue)
    assert "version" not in rendered
    assert rendered["role_version"] == str(catalogue["mde-linux"]["version"])


def test_a_role_renders_its_paths_and_typed_variables(catalogue):
    rendered = images.render_tool("mde-linux", catalogue)
    assert rendered["role_path"].endswith("/.cache/roles/ansible-role-mde-linux")
    assert rendered["role_vars"]["mde_linux_onboard"] is False
    assert rendered["role_vars"]["mde_linux_managed_config"]["antivirusEngine"]["enforcementLevel"] == "real_time"
    assert rendered["tests"]["role_path"].endswith("/.cache/roles/ansible-role-mde-linux-checks")
    assert rendered["tests"]["role_vars"] == {"mde_linux_checks_onboarded": False}


def test_mde_linux_is_never_onboarded_in_an_image(catalogue):
    """No image may carry an organisation's onboarding: each VM onboards after it boots."""
    assert catalogue["mde-linux"]["vars"]["mde_linux_onboard"] is False


def test_a_python_tool_lock_must_hold_every_package_it_names(catalogue):
    broken = copy.deepcopy(catalogue)
    broken["ansible"]["with"]["molecule"] = "0.0.1"
    assert any("is not for" in p and "molecule 0.0.1" in p for p in problems_for(broken, "ansible"))


def test_with_belongs_to_python_tools_only(catalogue):
    broken = copy.deepcopy(catalogue)
    broken["jq"]["with"] = {"x": "1"}
    assert "only a python tool installs packages with it" in problems_for(broken, "jq")


def test_pin_tools_writes_each_roles_commit(tmp_path, monkeypatch, catalogue):
    """pin-tools resolves a role's tag, and its tests' tag, to the commits it writes."""
    copy_of = tmp_path / "tools.yml"
    copy_of.write_text(images.CATALOGUE.read_text(encoding="utf-8"), encoding="utf-8")
    monkeypatch.setattr(images, "CATALOGUE", copy_of)
    commits = {"ansible-role-mde-linux": "a" * 40, "ansible-role-mde-linux-checks": "b" * 40}
    monkeypatch.setattr(images, "tag_commit", lambda repo, version: commits[images.repo_name(repo)])

    images.cmd_pin_tools(type("Args", (), {"tools": ["mde-linux"], "force": False})())

    block = images.tool_blocks(copy_of.read_text(encoding="utf-8"))["mde-linux"]
    assert f"    commit: {'a' * 40}" in block
    assert f"      commit: {'b' * 40}" in block


def test_tag_commit_follows_an_annotated_tag_to_its_commit(monkeypatch):
    listing = "1111111111111111111111111111111111111111\trefs/tags/1.2.0\n2222222222222222222222222222222222222222\trefs/tags/1.2.0^{}\n"
    monkeypatch.setattr(images, "git_network", lambda *args, **kwargs: listing)
    assert images.tag_commit("https://github.com/libre-devops/x", "1.2.0") == "2" * 40


def test_tag_commit_refuses_a_missing_tag(monkeypatch):
    monkeypatch.setattr(images, "git_network", lambda *args, **kwargs: "")
    with pytest.raises(images.Failure, match="has no tag 9.9.9"):
        images.tag_commit("https://github.com/libre-devops/x", "9.9.9")
