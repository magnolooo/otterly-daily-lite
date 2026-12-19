"""Tests for validate_plan.py.

Run either way:
    python3 -m pytest tests/test_validator.py
    python3 tests/test_validator.py
"""

import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "otterly-daily" / "scripts"))

import validate_plan  # noqa: E402


def load_example(name):
    return json.loads((ROOT / "examples" / name).read_text(encoding="utf-8"))


def codes(issues):
    return [issue["code"] for issue in issues]


def test_scenario_a_passes():
    plan = load_example("scenario-a.json")
    assert validate_plan.validate(plan) == []
    summary = validate_plan.summarize(plan)
    assert summary == {"human_added_minutes": 35, "ai_planned_minutes": 70}


def test_scenario_b_passes():
    plan = load_example("scenario-b.json")
    assert validate_plan.validate(plan) == []
    # Done work is excluded: only the 20-minute review remains.
    assert validate_plan.summarize(plan)["human_added_minutes"] == 20


def test_scenario_c_flags_deadline():
    issues = validate_plan.validate(load_example("scenario-c.json"))
    assert "deadline_missed" in codes(issues)
    flagged = [i for i in issues if i["code"] == "deadline_missed"]
    assert flagged[0]["task"] == "review-captions"


def test_blocked_variant_waits_honestly():
    issues = validate_plan.validate(load_example("scenario-blocked.json"))
    # Dependents are marked blocked, so no false "scheduled but waiting".
    assert "waiting_on_blocked" not in codes(issues)
    assert "overlap" not in codes(issues)


def test_overlap_flagged_on_human_lane():
    plan = {"tasks": [
        {"id": "rest", "title": "Rest", "owner": "rest",
         "start": "15:30", "end": "16:00"},
        {"id": "review", "title": "Review", "owner": "human",
         "start": "15:45", "end": "16:05"},
    ]}
    assert "overlap" in codes(validate_plan.validate(plan))


def test_human_and_ai_may_run_in_parallel():
    plan = {"tasks": [
        {"id": "outing", "title": "Out", "owner": "fixed",
         "start": "13:30", "end": "15:30"},
        {"id": "draft", "title": "AI draft", "owner": "ai",
         "start": "13:30", "end": "14:15"},
    ]}
    assert validate_plan.validate(plan) == []


def test_dependency_order_flagged():
    plan = {"tasks": [
        {"id": "pick", "title": "Pick", "owner": "human",
         "start": "13:00", "end": "13:15"},
        {"id": "draft", "title": "Draft", "owner": "ai",
         "start": "13:10", "end": "13:55", "depends_on": ["pick"]},
    ]}
    assert "dependency_order" in codes(validate_plan.validate(plan))


def test_scheduled_task_waiting_on_blocked_flagged():
    plan = {"tasks": [
        {"id": "pick", "title": "Pick", "owner": "human", "status": "blocked"},
        {"id": "draft", "title": "Draft", "owner": "ai",
         "start": "13:30", "end": "14:15", "depends_on": ["pick"]},
    ]}
    assert "waiting_on_blocked" in codes(validate_plan.validate(plan))


def test_deadline_and_duration_flagged():
    plan = {"tasks": [
        {"id": "late", "title": "Late", "owner": "human",
         "start": "16:50", "end": "17:10", "deadline": "17:00"},
        {"id": "zero", "title": "Zero", "owner": "ai",
         "start": "14:00", "end": "14:00"},
    ]}
    found = codes(validate_plan.validate(plan))
    assert "deadline_missed" in found
    assert "non_positive_duration" in found


def test_cli_exit_codes_and_json():
    script = str(ROOT / "skills" / "otterly-daily" / "scripts" / "validate_plan.py")
    ok = subprocess.run(
        [sys.executable, script, str(ROOT / "examples" / "scenario-a.json")],
        capture_output=True, text=True)
    assert ok.returncode == 0, ok.stdout + ok.stderr
    bad = subprocess.run(
        [sys.executable, script, "--json",
         str(ROOT / "examples" / "scenario-c.json")],
        capture_output=True, text=True)
    assert bad.returncode == 1
    payload = json.loads(bad.stdout)
    assert payload["ok"] is False
    assert any(i["code"] == "deadline_missed" for i in payload["issues"])


if __name__ == "__main__":
    failures = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print("PASS", name)
            except AssertionError as error:
                failures += 1
                print("FAIL", name, error)
    print("%d failure(s)" % failures)
    sys.exit(1 if failures else 0)
