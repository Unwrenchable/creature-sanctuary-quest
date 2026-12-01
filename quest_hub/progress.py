"""Tiny JSON progress tracker for the browser Quest Hub."""
from __future__ import annotations

import json
from pathlib import Path

PROGRESS_FILE = Path(__file__).resolve().parent / "progress.json"

DEFAULT = {
    "world_saved": False,
    "playground_done": False,
    "code_lab_passed": False,
    "terminal": {
        "meet_terminal": False,
        "python_version": False,
        "pip_install": False,
        "run_stage1": False,
        "run_pytest": False,
    },
}


def load_progress() -> dict:
    if PROGRESS_FILE.exists():
        data = json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
        merged = json.loads(json.dumps(DEFAULT))
        merged.update({k: v for k, v in data.items() if k != "terminal"})
        merged["terminal"].update(data.get("terminal", {}))
        return merged
    return json.loads(json.dumps(DEFAULT))


def save_progress(data: dict) -> None:
    PROGRESS_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


def mark(key: str, value: bool = True) -> dict:
    data = load_progress()
    if key.startswith("terminal."):
        data["terminal"][key.split(".", 1)[1]] = value
    else:
        data[key] = value
    save_progress(data)
    return data


def terminal_level(data: dict | None = None) -> int:
    """0–5: how far through the Terminal Dojo they are."""
    data = data or load_progress()
    order = ["meet_terminal", "python_version", "pip_install", "run_stage1", "run_pytest"]
    level = 0
    for step in order:
        if data["terminal"].get(step):
            level += 1
        else:
            break
    return level
