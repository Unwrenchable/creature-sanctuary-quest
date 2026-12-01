"""One-page Scratch-style adventure Hub — building blocks before code."""
from __future__ import annotations

import json
import subprocess
import sys
import traceback
from pathlib import Path

from flask import Flask, jsonify, redirect, render_template, request, url_for

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from quest_hub.hints_data import REFERENCE_CARDS, STEP_GOALS, STEP_HINTS  # noqa: E402
from quest_hub.progress import (  # noqa: E402
    STEP_ORDER,
    complete_step,
    goto_step,
    load_progress,
    mark,
    terminal_level,
)
from shared.world_loader import DEFAULT_WORLD, load_world  # noqa: E402

app = Flask(__name__)
app.secret_key = "quest-hub-local-learning-key"

WORLD_PATH = ROOT / "my_world.json"
DEMO_DIR = ROOT / "demo_world"


def _deep_update(base: dict, overlay: dict) -> None:
    for key, value in overlay.items():
        if isinstance(value, dict) and isinstance(base.get(key), dict):
            _deep_update(base[key], value)
        else:
            base[key] = value


@app.context_processor
def inject_globals():
    progress = load_progress()
    return {
        "progress": progress,
        "terminal_level": terminal_level(progress),
        "world": load_world(),
        "steps": STEP_ORDER,
        "step_i": STEP_ORDER.index(progress.get("step", "welcome"))
        if progress.get("step", "welcome") in STEP_ORDER
        else 0,
        "step_hints": STEP_HINTS,
        "step_goals": STEP_GOALS,
        "reference_cards": REFERENCE_CARDS,
    }


_CODE_LAB_TEMPLATE = """# Only change the insides of the functions.
# hunger / energy / xp are the engine words (your world gives them fun labels).

def create_creature(name: str, species: str) -> dict:
    # Make a backpack (dict) with name, species, hunger=50, energy=50, xp=0
    pass

def feed_creature(pet: dict) -> dict:
    # hunger goes down by 20 (not below 0). xp goes up by 10.
    return pet

def rest_creature(pet: dict) -> dict:
    # energy up by 25 (max 100). hunger up by 10.
    return pet

def train_creature(pet: dict) -> dict:
    # if energy >= 20: energy -20, hunger +15, xp +30
    return pet
"""


@app.route("/")
def home():
    """Single-page adventure — no tabs."""
    return render_template(
        "adventure.html",
        demos=_demo_names(),
        code_template=_CODE_LAB_TEMPLATE,
    )


def _demo_names() -> list[str]:
    if not DEMO_DIR.exists():
        return []
    return sorted(p.stem for p in DEMO_DIR.glob("*.json"))


# --- Legacy routes redirect into the one-pager ---
@app.route("/world")
@app.route("/playground")
@app.route("/code-lab")
@app.route("/terminal")
@app.route("/map")
@app.route("/curve")
def legacy_redirect():
    return redirect(url_for("home"))


@app.post("/api/goto/<step_id>")
def api_goto(step_id: str):
    data = goto_step(step_id)
    return jsonify({"ok": True, "step": data.get("step"), "completed": data.get("completed")})


@app.post("/api/complete/<step_id>")
def api_complete(step_id: str):
    data = complete_step(step_id)
    return jsonify({"ok": True, "step": data.get("step"), "completed": data.get("completed")})


@app.post("/api/world")
def api_world():
    if request.is_json:
        body = request.get_json(silent=True) or {}
        theme = str(body.get("theme", "My World")).strip() or "My World"
        entity = str(body.get("entity_word", "hero")).strip() or "hero"
        types = body.get("types") or ["Spark", "Echo", "Pixel"]
        pack = body.get("pack") or ""
    else:
        theme = request.form.get("theme", "My World").strip() or "My World"
        entity = request.form.get("entity_word", "hero").strip() or "hero"
        types_raw = request.form.get("types", "")
        types = [t.strip() for t in types_raw.split(",") if t.strip()] or ["Spark", "Echo", "Pixel"]
        pack = request.form.get("pack") or ""

    if pack:
        src = DEMO_DIR / f"{Path(pack).name}.json"
        if src.exists():
            WORLD_PATH.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
            # overlay theme rename if provided
            world = json.loads(WORLD_PATH.read_text(encoding="utf-8"))
            if theme and theme != "My World":
                world["theme"] = theme
            WORLD_PATH.write_text(json.dumps(world, indent=2), encoding="utf-8")
            data = complete_step("world")
            return jsonify({"ok": True, "world": load_world(), "step": data["step"], "completed": data["completed"]})

    world = json.loads(json.dumps(DEFAULT_WORLD))
    overlay = {
        "theme": theme,
        "tagline": f"A game about {entity}s that I invented!",
        "entity_word": entity,
        "entity_word_plural": entity + "s",
        "types": types[:5] if isinstance(types, list) else ["Spark", "Echo", "Pixel"],
        "default_name": "Rookie",
        "default_type": (types[0] if isinstance(types, list) and types else "Spark"),
        "flavor": {
            "welcome": f"Welcome to {theme}!",
            "hatch": "joined your team!",
            "quit": "See you next time!",
        },
    }
    _deep_update(world, overlay)
    WORLD_PATH.write_text(json.dumps(world, indent=2), encoding="utf-8")
    data = complete_step("world")
    return jsonify({"ok": True, "world": load_world(), "step": data["step"], "completed": data["completed"]})


@app.post("/api/code-lab")
def api_code_lab():
    code = (request.get_json(silent=True) or {}).get("code") or request.form.get("code", "")
    result = _run_stage1_lab(code)
    if result.get("passed"):
        complete_step("code_lab")
        lab_out = ROOT / "stage_1_terminal_pet" / "lab_submission.py"
        lab_out.write_text(code, encoding="utf-8")
    return jsonify(result)


@app.post("/api/terminal/<belt>")
def api_terminal(belt: str):
    allowed = {
        "meet_terminal",
        "python_version",
        "pip_install",
        "run_stage1",
        "run_pytest",
    }
    if belt not in allowed:
        return jsonify({"ok": False}), 400
    progress = load_progress()
    order = ["meet_terminal", "python_version", "pip_install", "run_stage1", "run_pytest"]
    idx = order.index(belt)
    if idx > 0 and not progress["terminal"].get(order[idx - 1]):
        return jsonify({"ok": False, "error": "Finish the earlier belt first"}), 400
    mark(f"terminal.{belt}", True)
    if belt == "run_pytest":
        complete_step("terminal")
        complete_step("graduate")
    return jsonify({"ok": True, "level": terminal_level()})


@app.post("/api/check-python")
def api_check_python():
    try:
        out = subprocess.check_output([sys.executable, "--version"], text=True, timeout=10)
        mark("terminal.python_version", True)
        return jsonify({"ok": True, "version": out.strip()})
    except Exception as exc:
        return jsonify({"ok": False, "error": str(exc)}), 500


def _run_stage1_lab(code: str) -> dict:
    forbidden = ("import ", "__", "open(", "exec(", "eval(", "subprocess", "Path(")
    for bad in forbidden:
        if bad in code:
            return {"passed": False, "log": [f"Blocked for safety: `{bad}` isn't allowed here."]}

    ns: dict = {}
    try:
        compiled = compile(code, "<code_lab>", "exec")
        exec(
            compiled,
            {
                "__builtins__": {
                    "range": range,
                    "min": min,
                    "max": max,
                    "print": print,
                    "dict": dict,
                    "str": str,
                    "int": int,
                    "bool": bool,
                    "len": len,
                }
            },
            ns,
        )
    except Exception as exc:
        return {"passed": False, "log": [f"Python got confused: {exc}", traceback.format_exc(limit=1)]}

    needed = ["create_creature", "feed_creature", "rest_creature", "train_creature"]
    missing = [n for n in needed if n not in ns or not callable(ns[n])]
    if missing:
        return {"passed": False, "log": [f"Still need to finish: {', '.join(missing)}"]}

    log: list[str] = []
    try:
        pet = ns["create_creature"]("Kai", "Spark")
        assert isinstance(pet, dict)
        assert pet.get("hunger") == 50 and pet.get("energy") == 50 and pet.get("xp") == 0
        log.append("✓ create works")
        ns["feed_creature"](pet)
        assert pet["hunger"] == 30 and pet["xp"] == 10
        log.append("✓ feed works")
        pet.update({"hunger": 30, "energy": 50, "xp": 10})
        ns["rest_creature"](pet)
        assert pet["energy"] == 75
        log.append("✓ rest works")
        pet.update({"energy": 75, "hunger": 40, "xp": 10})
        ns["train_creature"](pet)
        assert pet["energy"] == 55 and pet["xp"] == 40
        log.append("✓ train works")
        log.append("🎉 You built the engine!")
        return {"passed": True, "log": log}
    except AssertionError:
        log.append("Hmm — one check failed. Look at the block recipes again.")
        return {"passed": False, "log": log}
    except Exception as exc:
        log.append(f"Runtime oops: {exc}")
        return {"passed": False, "log": log}


@app.get("/health")
def health():
    return {"ok": True, "hub": "adventure"}


if __name__ == "__main__":
    print("Quest Adventure → http://127.0.0.1:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
