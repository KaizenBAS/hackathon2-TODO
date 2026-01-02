import pytest
import subprocess
import sys
import os

def run_cli(args):
    env = dict(os.environ)
    env["PYTHONPATH"] = "."
    result = subprocess.run(
        [sys.executable, "src/main.py"] + args,
        capture_output=True,
        text=True,
        env=env
    )
    return result

def test_cli_update():
    # Since in-memory, we can only verify it doesn't crash or it handles missing
    result = run_cli(["update", "--id", "1", "--title", "New"])
    assert "Error: Task with ID 1 not found" in result.stdout

def test_cli_toggle():
    result = run_cli(["toggle", "--id", "1"])
    assert "Error: Task with ID 1 not found" in result.stdout
