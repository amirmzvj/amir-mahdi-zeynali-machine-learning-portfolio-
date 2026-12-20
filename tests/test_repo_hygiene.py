"""LICENSE and CI workflow must stay present and well-formed."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_license_is_mit():
    text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert "MIT License" in text
    assert "Copyright (c) 2026 Amir Mahdi Zeynali" in text
    assert "Permission is hereby granted" in text


def test_ci_workflow_is_valid_yaml_and_runs_pytest():
    path = ROOT / ".github" / "workflows" / "ci.yml"
    assert path.is_file(), ".github/workflows/ci.yml is missing"
    workflow = yaml.safe_load(path.read_text(encoding="utf-8"))

    # PyYAML (YAML 1.1) parses the bare key ``on`` as boolean True.
    triggers = workflow.get("on", workflow.get(True))
    assert triggers is not None, "workflow has no triggers"
    assert "push" in triggers and "pull_request" in triggers

    jobs = workflow.get("jobs") or {}
    assert jobs, "workflow has no jobs"
    run_commands = [
        step.get("run", "")
        for job in jobs.values()
        for step in job.get("steps", [])
        if isinstance(step, dict)
    ]
    assert any("pytest" in cmd for cmd in run_commands), run_commands
    assert any("requirements-dev.txt" in cmd for cmd in run_commands), run_commands
