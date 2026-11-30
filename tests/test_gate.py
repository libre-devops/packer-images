"""The audit gate, against the real exception registry and synthetic goss reports: it passes only
when every failed check is covered by a current exception, and every exception is still needed."""

import json

import images
import pytest

IMAGE, TARGET = "ubuntu-24.04", "qemu"


@pytest.fixture(autouse=True)
def fixed_today(monkeypatch):
    """Within every entry's review date, whatever day the tests run."""
    monkeypatch.setenv("EXCEPTIONS_TODAY", "2026-12-01")


def covered_controls() -> dict[str, images.Entry]:
    image = images.Image.load(IMAGE)
    disabled = images.load_profile(image, TARGET).disabled_controls()
    return {
        control: entry
        for entry in images.load_registry()
        if entry.active
        for control in images.image_covers(entry, image, TARGET)
        if control not in disabled
    }


def failing_result(control: str, entry: images.Entry) -> dict:
    """A failed check for a control, with the output a findings entry expects to see."""
    allowed = images.allowed_findings(entry, images.Image.load(IMAGE).lineage) or []
    line = "\n".join(f'Kernel module: "{name}" is not fully disabled' for name in allowed)
    return {"title": f"{control} | a check", "meta": {"CIS_ID": [control]}, "successful": False, "summary-line": line}


def passing_result(control: str) -> dict:
    return {"title": f"{control} | a check", "meta": {"CIS_ID": [control]}, "successful": True}


def run_gate(tmp_path, results: list[dict]) -> None:
    report = tmp_path / "report.json"
    report.write_text(json.dumps({"results": results, "summary": {"test-count": len(results)}}), encoding="utf-8")
    args = type("Args", (), {"image": IMAGE, "target": TARGET, "report": str(report), "summary": str(tmp_path / "summary.md")})()
    images.cmd_gate(args)


def the_covered_failures() -> list[dict]:
    return [failing_result(control, entry) for control, entry in covered_controls().items()]


def test_passes_when_every_failure_is_covered(tmp_path):
    run_gate(tmp_path, the_covered_failures() + [passing_result("9.9.9")])
    assert "every exception is current and still needed" in (tmp_path / "summary.md").read_text(encoding="utf-8")


def test_fails_on_a_failure_no_exception_covers(tmp_path):
    with pytest.raises(images.Failure):
        run_gate(tmp_path, the_covered_failures() + [failing_result("9.9.9", images.load_registry()[0])])
    assert "9.9.9 failed and no exception covers it" in (tmp_path / "summary.md").read_text(encoding="utf-8")


def test_fails_on_an_exception_whose_control_now_passes(tmp_path):
    control, entry = next(iter(covered_controls().items()))
    results = [r for r in the_covered_failures() if r["meta"]["CIS_ID"] != [control]] + [passing_result(control)]
    with pytest.raises(images.Failure):
        run_gate(tmp_path, results)
    assert f"{entry.id} covers {control}, which passed" in (tmp_path / "summary.md").read_text(encoding="utf-8")


def test_a_target_has_its_own_findings_before_the_image():
    """Azure keeps udf for its provisioning disc; the QEMU target does not."""
    entry = next(e for e in images.load_registry() if e.id == "EX-002")
    lineage = images.Image.load("azdo-agent-ubuntu-24.04").lineage
    assert "udf" in images.allowed_findings(entry, lineage, "azure-arm")
    assert "udf" not in images.allowed_findings(entry, lineage, "qemu")
    assert "udf" not in images.allowed_findings(entry, lineage)


def test_fails_on_a_finding_the_exception_does_not_accept(tmp_path):
    """EX-002 accepts named filesystem modules only: another module left loadable fails the gate."""
    results = the_covered_failures()
    for result in results:
        if "Kernel module" in result.get("summary-line", ""):
            result["summary-line"] += '\nKernel module: "cramfs" is not fully disabled'
    with pytest.raises(images.Failure):
        run_gate(tmp_path, results)
    assert "the audit also found cramfs" in (tmp_path / "summary.md").read_text(encoding="utf-8")
