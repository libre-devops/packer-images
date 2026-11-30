"""The CIS audit and the CIS score as test results for libre_devops.test_results_report: the audit
with the exception registry as waivers, agreeing with the gate, and OpenSCAP's results with a raw
score, against synthetic reports."""

import json

import images
import pytest
from test_gate import IMAGE, TARGET, covered_controls, failing_result, passing_result

XCCDF_NS = "http://checklists.nist.gov/xccdf/1.2"


@pytest.fixture(autouse=True)
def fixed_today(monkeypatch):
    monkeypatch.setenv("EXCEPTIONS_TODAY", "2026-12-01")


def goss_report(results: list[dict]) -> dict:
    return {"results": results, "summary": {"test-count": len(results)}}


def audit(results: list[dict]) -> dict:
    return images.audit_results(images.Image.load(IMAGE), TARGET, goss_report(results))


def checks_by_id(data: dict) -> dict[str, dict]:
    return {check["id"]: check for check in data["suite"]["checks"]}


def test_every_covered_failure_has_a_waiver_and_nothing_else_does():
    covered = covered_controls()
    data = audit([failing_result(c, e) for c, e in covered.items()] + [failing_result("9.9.9", next(iter(covered.values())))])
    waived = {w["check"] for w in data["waivers"]}
    assert waived == set(covered)
    assert checks_by_id(data)["9.9.9"]["status"] == "failed"
    assert all(w["reference"].startswith("EX-") and w["suite"] == images.AUDIT_SUITE for w in data["waivers"])


def test_a_covered_control_that_passed_keeps_its_waiver_so_the_report_shows_it_unused():
    control, entry = next(iter(covered_controls().items()))
    data = audit([passing_result(control)])
    assert checks_by_id(data)[control]["status"] == "passed"
    assert any(w["check"] == control and w["reference"] == entry.id for w in data["waivers"])


def test_a_control_switched_off_is_reported_skipped_with_its_exception():
    image = images.Image.load("rhel-9")
    disabled = images.load_profile(image, "qemu").disabled_controls()
    data = images.audit_results(image, "qemu", goss_report([passing_result("9.9.9")]))
    checks = checks_by_id(data)
    for control in disabled:
        assert checks[control]["status"] == "skipped"
        assert "Switched off in the hardening profile" in checks[control]["detail"]
    assert not {w["check"] for w in data["waivers"]} & disabled


def test_a_failure_with_findings_the_exception_does_not_accept_is_not_waived():
    results = [failing_result(c, e) for c, e in covered_controls().items()]
    found = next(r for r in results if "Kernel module" in r.get("summary-line", ""))
    found["summary-line"] += '\nKernel module: "cramfs" is not fully disabled'
    control = found["meta"]["CIS_ID"][0]
    assert control not in {w["check"] for w in audit(results)["waivers"]}


def test_a_check_of_two_controls_names_each_by_its_own_title():
    result = {
        "title": "1.7.2 | Ensure the banner is right\n1.7.5 | Ensure access to /etc/issue is configured",
        "meta": {"CIS_ID": ["1.7.2", "1.7.5"]},
        "successful": True,
    }
    checks = checks_by_id(audit([result]))
    assert checks["1.7.2"]["name"] == "Ensure the banner is right"
    assert checks["1.7.5"]["name"] == "Ensure access to /etc/issue is configured"
    assert checks["1.7.2"]["category"] == "1 Initial Setup"


def test_goss_metadata_is_not_a_control():
    metadata = {"title": "Benchmark MetaData", "meta": {"benchmark_version": "1.0.0"}, "successful": True}
    assert "Benchmark_MetaData" not in checks_by_id(audit([metadata, passing_result("9.9.9")]))


def oscap_results(tmp_path, outcomes: dict[str, str]) -> str:
    rules = "".join(
        f'<Rule id="xccdf_org.ssgproject.content_rule_{rule}" severity="medium"><title>Rule {rule}</title>'
        f'<reference href="https://www.cisecurity.org/benchmark/ubuntu_linux/">5.{n}</reference>'
        f'<reference href="https://www.cisecurity.org/controls/">4</reference></Rule>'
        for n, rule in enumerate(outcomes, 1)
    )
    results = "".join(
        f'<rule-result idref="xccdf_org.ssgproject.content_rule_{rule}" severity="medium"><result>{outcome}</result></rule-result>'
        for rule, outcome in outcomes.items()
    )
    path = tmp_path / "results.xml"
    path.write_text(
        f'<Benchmark xmlns="{XCCDF_NS}" id="b"><version>0.1.82</version>'
        f'<Profile id="xccdf_org.ssgproject.content_profile_cis_level1_server"><title>CIS Level 1 - Server</title></Profile>{rules}'
        f'<TestResult id="t" start-time="2026-12-01T10:00:00" end-time="2026-12-01T10:05:00">'
        f'<profile idref="xccdf_org.ssgproject.content_profile_cis_level1_server"/>{results}</TestResult></Benchmark>',
        encoding="utf-8",
    )
    return path


def test_the_score_is_passed_over_passed_and_failed(tmp_path):
    outcomes = {"a": "pass", "b": "pass", "c": "pass", "d": "fail", "e": "notapplicable", "f": "notchecked", "g": "error", "h": "notselected"}
    data = images.score_results(oscap_results(tmp_path, outcomes), "cis_level1_server", 85)
    score = data["checks"][0]
    assert score["metrics"] == {"score_percent": 75.0, "rules_passed": 3, "rules_failed": 1}
    assert score["status"] == "failed" and score["severity"] == "critical"
    statuses = {c["id"]: c["status"] for c in data["checks"][1:]}
    assert statuses == {"a": "passed", "b": "passed", "c": "passed", "d": "failed", "e": "skipped", "f": "skipped", "g": "error"}
    assert data["checks"][1]["detail"].startswith("CIS 5.1:")
    assert data["properties"]["content"] == "SCAP Security Guide 0.1.82"
    json.dumps(data)


def test_the_score_passes_at_its_bar_and_level_2_is_only_reported(tmp_path):
    path = oscap_results(tmp_path, {"a": "pass", "b": "pass", "c": "pass", "d": "pass", "e": "pass", "f": "fail"})
    assert images.score_results(path, "cis_level1_server", 83)["checks"][0]["status"] == "passed"
    level2 = images.score_results(path, "cis_level2_server", None)["checks"][0]
    assert level2["status"] == "passed" and level2["severity"] == "info"


def test_an_image_can_set_its_own_score_bar():
    image = images.Image.load(IMAGE)
    image.spec["score"] = {"min_percent": 90}
    assert images.validate_score(image) == [] and images.score_min_percent(image) == 90
    image.spec["score"] = {"min_percent": 101}
    assert images.validate_score(image)
    image.spec["score"] = {"minimum": 90}
    assert images.validate_score(image)


def test_level_2_lists_only_what_level_1_does_not_but_scores_every_rule(tmp_path):
    level1 = tmp_path / "level1"
    level2 = tmp_path / "level2"
    level1.mkdir()
    level2.mkdir()
    one = oscap_results(level1, {"a": "pass", "b": "fail"})
    two = oscap_results(level2, {"a": "pass", "b": "pass", "c": "fail"})
    data = images.score_results(two, "cis_level2_server", None, beside=one)
    assert [c["id"] for c in data["checks"]] == ["score", "b", "c"]
    assert data["checks"][0]["metrics"] == {"score_percent": 66.7, "rules_passed": 2, "rules_failed": 1}


def test_the_audit_keeps_at_most_64_kib_of_a_checks_output():
    control, entry = next(iter(covered_controls().items()))
    result = failing_result(control, entry) | {"summary-line": "x" * 200_000}
    output = checks_by_id(audit([result]))[control]["output"]
    assert len(output) < 70_000 and output.endswith("more characters in the goss report]")


def output_after_test(tmp_path, level1: dict[str, str], gate: str, tests: bool = False):
    """output/<image>/<target>/ as a test leaves it, with a score at Level 1 and Level 2."""
    out = tmp_path / "out"
    (out / "score" / "report").mkdir(parents=True)
    (out / "audit" / "report").mkdir(parents=True)
    one = oscap_results(tmp_path, level1)
    (out / "score" / "cis_level1_server.json").write_text(json.dumps(images.score_results(one, "cis_level1_server", 85)))
    (out / "score" / "cis_level2_server.json").write_text(json.dumps(images.score_results(one, "cis_level2_server", None)))
    report = {
        "title": "CIS score",
        "verdict": "passed",
        "generated": "2026-12-01T10:06:00Z",
        "summary": {"passed": 1},
        "properties": {"commit": "0123456789ab", "run": "https://github.com/o/r/actions/runs/1", "content": "SCAP Security Guide 0.1.82"},
    }
    (out / "score" / "report" / "test-results.json").write_text(json.dumps(report))
    (out / "score" / "report" / "test-results.md").write_text("# CIS score\n")
    (out / "audit" / "summary.md").write_text(f"## Audit\n\n{gate}\n")
    (out / "audit" / "report" / "test-results.md").write_text("# CIS audit\n")
    if tests:
        (out / "tests").mkdir()
        (out / "tests" / "test-results.json").write_text(json.dumps({"verdict": "failed", "summary": {"passed": 40, "failed": 2, "skipped": 3}}))
        (out / "tests" / "test-results.md").write_text("# Tools' tests\n")
    return out


def test_a_published_page_carries_each_score_its_badge_and_the_gate(tmp_path):
    out = output_after_test(tmp_path, {"a": "pass", "b": "pass", "c": "pass", "d": "pass", "e": "pass", "f": "fail"}, images.GATE_PASSED)
    record = images.results_record(out, "rhel-9", "qemu")
    assert [s["level"] for s in record["scores"]] == ["Level 1 Server", "Level 2 Server"]
    assert record["audit"]["gate"] == "passed" and record["tests"] is None
    files = images.results_page(record, out, "https://github.com/o/r")
    assert sorted(files) == ["README.md", "audit.md", "level1.json", "level2.json", "results.json", "score.md"]
    assert json.loads(files["level1.json"]) == {"schemaVersion": 1, "label": "CIS Level 1 Server", "message": "83.3%", "color": "red"}
    assert json.loads(files["level2.json"])["color"] == "blue"
    assert "**83.3%** (5 of 6 rules), at least 85% needed: failed" in files["README.md"]
    assert "[`0123456789ab`](https://github.com/o/r/commit/0123456789ab)" in files["README.md"]
    assert files["audit.md"].startswith("## Audit") and "# CIS audit" in files["audit.md"]
    assert json.loads(files["results.json"]) == record


def test_a_failed_gate_and_the_tools_tests_are_published(tmp_path):
    out = output_after_test(tmp_path, {"a": "pass"}, f"{images.GATE_FAILED} with 1 problem(s):**", tests=True)
    record = images.results_record(out, "gh-runner-rhel-9", "qemu")
    assert record["audit"]["gate"] == "failed"
    files = images.results_page(record, out)
    assert "| Tools' tests | Failed: 40 passed, 2 failed, 3 skipped |" in files["README.md"]
    assert "tests.md" in files and json.loads(files["level1.json"])["color"] == "brightgreen"


def test_a_run_that_stopped_before_the_score_publishes_nothing(tmp_path):
    (tmp_path / "audit").mkdir()
    assert images.results_record(tmp_path, "rhel-9", "qemu") is None


def test_the_index_has_a_row_for_each_image_and_marks_a_score_under_its_bar(tmp_path):
    passing = images.results_record(output_after_test(tmp_path / "a", {"a": "pass"}, images.GATE_PASSED), "ubuntu-24.04", "qemu")
    failing = images.results_record(output_after_test(tmp_path / "b", {"a": "pass", "b": "fail"}, images.GATE_PASSED), "rhel-9", "qemu")
    index = images.results_index([passing, failing])
    rows = [line for line in index.splitlines() if line.startswith("| [")]
    assert [row.split("]")[0] for row in rows] == ["| [rhel-9", "| [ubuntu-24.04"]
    assert "**50.0%, under the bar**" in rows[0] and "| 100.0% |" in rows[1]
    assert "1 December 2026" in rows[0]
    assert "No results yet." in images.results_index([])


def test_a_forge_modules_sha256_is_written_into_its_entry(monkeypatch):
    block = (
        "  openvox:\n    method: role\n    vars:\n      openvox_modules:\n"
        "        - name: libredevops-mde_linux\n"
        "          # renovate: datasource=puppet-forge depName=libredevops/mde_linux\n"
        "          version: 1.0.0\n"
        '          sha256: ""\n'
        "        - name: libredevops-azure_arc\n          version: 1.0.0\n          sha256: \"" + "0" * 64 + "\"\n"
    )
    monkeypatch.setattr(images, "forge_module_sha256", lambda slug, version: "a" * 64 if slug.endswith("mde_linux") else "b" * 64)
    updated = images.pin_forge_module("openvox", block, {"name": "libredevops-mde_linux", "version": "1.0.0"})
    updated = images.pin_forge_module("openvox", updated, {"name": "libredevops-azure_arc", "version": "1.0.0"})
    assert f'sha256: "{"a" * 64}"' in updated and f'sha256: "{"b" * 64}"' in updated
    assert "renovate: datasource=puppet-forge" in updated
