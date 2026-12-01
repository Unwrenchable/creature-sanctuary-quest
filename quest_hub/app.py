"""Browser Quest Hub — learn in the browser, earn the terminal gradually."""
from __future__ import annotations

import json
import subprocess
import sys
import traceback
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, url_for

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from quest_hub.journey import annotate_journey, current_step, next_after, step_by_id  # noqa: E402
from quest_hub.progress import load_progress, mark, terminal_level  # noqa: E402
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
    journey = annotate_journey(progress)
    return {
        "progress": progress,
        "terminal_level": terminal_level(progress),
        "world": load_world(),
        "journey": journey,
        "focus": current_step(progress),
    }


@app.route("/")
def home():
    progress = load_progress()
    return render_template(
        "home.html",
        focus=current_step(progress),
        upcoming=next_after(current_step(progress)["id"], progress),
    )


@app.route("/map")
@app.route("/curve")
def curve():
    """Visual full map ( /curve kept as alias )."""
    return render_template("map.html")


@app.route("/world", methods=["GET", "POST"])
def world_builder():
    if request.method == "POST":
        types_raw = request.form.get("types", "")
        types = [t.strip() for t in types_raw.split(",") if t.strip()]
        world = json.loads(json.dumps(DEFAULT_WORLD))
        overlay = {
            "theme": request.form.get("theme", "").strip() or "My World",
            "tagline": request.form.get("tagline", "").strip(),
            "entity_word": request.form.get("entity_word", "").strip() or "hero",
            "entity_word_plural": request.form.get("entity_word_plural", "").strip() or "heroes",
            "types": types or ["Spark", "Echo", "Pixel"],
            "default_name": request.form.get("default_name", "").strip() or "Rookie",
            "default_type": (types[0] if types else "Spark"),
            "stats": {
                "hunger": {
                    "label": request.form.get("stat_hunger", "Need").strip() or "Need",
                    "emoji": request.form.get("emoji_hunger", "✨").strip() or "✨",
                },
                "energy": {
                    "label": request.form.get("stat_energy", "Energy").strip() or "Energy",
                    "emoji": request.form.get("emoji_energy", "⚡").strip() or "⚡",
                },
                "xp": {
                    "label": request.form.get("stat_xp", "XP").strip() or "XP",
                    "emoji": request.form.get("emoji_xp", "⭐").strip() or "⭐",
                },
            },
            "actions": {
                "feed": {
                    "label": request.form.get("act_feed", "Care").strip() or "Care",
                    "emoji": "🍎",
                    "menu": "1",
                },
                "rest": {
                    "label": request.form.get("act_rest", "Rest").strip() or "Rest",
                    "emoji": "💤",
                    "menu": "2",
                },
                "train": {
                    "label": request.form.get("act_train", "Train").strip() or "Train",
                    "emoji": "💪",
                    "menu": "3",
                },
                "battle": {
                    "label": request.form.get("act_battle", "Challenge").strip() or "Challenge",
                    "emoji": "⚔️",
                    "menu": "6",
                },
            },
            "flavor": {
                "welcome": request.form.get("welcome", "").strip() or "Welcome!",
                "hatch": request.form.get("hatch", "").strip() or "joined!",
                "quit": request.form.get("quit", "").strip() or "See you!",
            },
            "creative_notes": request.form.get("creative_notes", "").strip(),
        }
        _deep_update(world, overlay)
        WORLD_PATH.write_text(json.dumps(world, indent=2), encoding="utf-8")
        mark("world_saved", True)
        flash("World passport saved to my_world.json — your story is locked in!", "success")
        return redirect(url_for("world_builder"))

    demos = sorted(p.stem for p in DEMO_DIR.glob("*.json")) if DEMO_DIR.exists() else []
    return render_template(
        "world.html",
        demos=demos,
        current=load_world(),
        step=step_by_id("world"),
    )


@app.route("/world/demo/<name>", methods=["POST"])
def load_demo(name: str):
    safe = Path(name).name
    src = DEMO_DIR / f"{safe}.json"
    if not src.exists():
        flash("Demo pack not found.", "error")
        return redirect(url_for("world_builder"))
    WORLD_PATH.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
    mark("world_saved", True)
    flash(f"Loaded demo pack '{safe}'. Remix the names so it becomes yours!", "success")
    return redirect(url_for("world_builder"))


@app.route("/playground")
def playground():
    return render_template("playground.html", step=step_by_id("playground"))


@app.route("/playground/done", methods=["POST"])
def playground_done():
    mark("playground_done", True)
    flash("Mechanics playground complete — you felt the engine before coding it!", "success")
    return redirect(url_for("code_lab"))


@app.route("/code-lab", methods=["GET", "POST"])
def code_lab():
    result = None
    starter_path = ROOT / "stage_1_terminal_pet" / "starter.py"
    default_code = starter_path.read_text(encoding="utf-8") if starter_path.exists() else ""
    # Strip game_loop noise for the lab — keep function TODOs focus
    if "def create_creature" in default_code:
        # Provide a focused template for the browser lab
        default_code = _CODE_LAB_TEMPLATE

    if request.method == "POST":
        code = request.form.get("code", "")
        result = _run_stage1_lab(code)
        if result.get("passed"):
            mark("code_lab_passed", True)
            # Also write functions into starter.py? Better write a lab_solution sidecar
            lab_out = ROOT / "stage_1_terminal_pet" / "lab_submission.py"
            lab_out.write_text(code, encoding="utf-8")
            flash("Code lab passed! Rank up — Terminal Dojo is ready when you are.", "success")
        else:
            flash("Not yet — read the hints and try again. Bugs mean you're coding!", "error")

    return render_template(
        "code_lab.html",
        default_code=request.form.get("code", default_code),
        result=result,
        step=step_by_id("code_lab"),
    )


_CODE_LAB_TEMPLATE = '''# Stage 1 Code Lab — fill the TODOs, then hit Run Checks
# Engine keys stay hunger/energy/xp (your world file only changes labels)

def create_creature(name: str, species: str) -> dict:
    # TODO 1: return dict with name, species, hunger=50, energy=50, xp=0
    pass

def feed_creature(pet: dict) -> dict:
    # TODO 2: hunger = max(0, hunger-20); xp += 10
    return pet

def rest_creature(pet: dict) -> dict:
    # TODO 3: energy = min(100, energy+25); hunger += 10
    return pet

def train_creature(pet: dict) -> dict:
    # TODO 4: if energy >= 20: energy-=20; hunger+=15; xp+=30 else print tired
    return pet
'''


def _run_stage1_lab(code: str) -> dict:
    """Run Stage 1 contract tests on submitted code (no imports allowed)."""
    forbidden = ("import ", "__", "open(", "exec(", "eval(", "subprocess", "Path(")
    for bad in forbidden:
        if bad in code:
            return {"passed": False, "log": [f"Blocked for safety: `{bad}` isn't allowed in the lab."]}

    ns: dict = {}
    try:
        compiled = compile(code, "<code_lab>", "exec")
        exec(compiled, {"__builtins__": {"range": range, "min": min, "max": max, "print": print, "dict": dict, "str": str, "int": int, "bool": bool, "len": len}}, ns)
    except Exception as exc:
        return {"passed": False, "log": [f"Python error: {exc}", traceback.format_exc(limit=2)]}

    needed = ["create_creature", "feed_creature", "rest_creature", "train_creature"]
    missing = [n for n in needed if n not in ns or not callable(ns[n])]
    if missing:
        return {"passed": False, "log": [f"Missing functions: {', '.join(missing)}"]}

    log: list[str] = []
    try:
        pet = ns["create_creature"]("Kai", "Comet Scout")
        assert isinstance(pet, dict)
        assert pet["hunger"] == 50 and pet["energy"] == 50 and pet["xp"] == 0
        log.append("✓ create_creature")

        ns["feed_creature"](pet)
        assert pet["hunger"] == 30 and pet["xp"] == 10
        pet["hunger"] = 10
        ns["feed_creature"](pet)
        assert pet["hunger"] == 0
        log.append("✓ feed_creature")

        pet.update({"hunger": 30, "energy": 50, "xp": 10})
        ns["rest_creature"](pet)
        assert pet["energy"] == 75 and pet["hunger"] == 40
        pet["energy"] = 90
        ns["rest_creature"](pet)
        assert pet["energy"] == 100
        log.append("✓ rest_creature")

        pet.update({"energy": 75, "hunger": 40, "xp": 10})
        ns["train_creature"](pet)
        assert pet["energy"] == 55 and pet["xp"] == 40
        pet["energy"] = 10
        xp_before = pet["xp"]
        ns["train_creature"](pet)
        assert pet["xp"] == xp_before
        log.append("✓ train_creature")
        log.append("🎉 CODE LAB COMPLETE")
        return {"passed": True, "log": log}
    except AssertionError as exc:
        log.append(f"Check failed: {exc}")
        return {"passed": False, "log": log}
    except Exception as exc:
        log.append(f"Runtime error: {exc}")
        return {"passed": False, "log": log}


@app.route("/terminal", methods=["GET", "POST"])
def terminal_dojo():
    progress = load_progress()
    if request.method == "POST":
        step = request.form.get("step", "")
        allowed = {
            "meet_terminal",
            "python_version",
            "pip_install",
            "run_stage1",
            "run_pytest",
        }
        if step in allowed:
            # Gate: must complete prior steps
            order = ["meet_terminal", "python_version", "pip_install", "run_stage1", "run_pytest"]
            idx = order.index(step)
            if idx > 0 and not progress["terminal"].get(order[idx - 1]):
                flash("Finish the previous Terminal Dojo belt first!", "error")
            else:
                mark(f"terminal.{step}", True)
                flash(f"Belt earned: {step.replace('_', ' ')}!", "success")
        return redirect(url_for("terminal_dojo"))

    return render_template(
        "terminal_dojo.html",
        level=terminal_level(progress),
        step=step_by_id("terminal"),
    )


@app.route("/terminal/check-python", methods=["POST"])
def check_python():
    try:
        out = subprocess.check_output([sys.executable, "--version"], text=True, timeout=10)
        mark("terminal.python_version", True)
        flash(f"Detected: {out.strip()} — nice!", "success")
    except Exception as exc:
        flash(f"Could not detect Python from the hub: {exc}", "error")
    return redirect(url_for("terminal_dojo"))


@app.get("/health")
def health():
    return {"ok": True, "hub": "quest_hub"}


if __name__ == "__main__":
    print("Quest Hub → http://127.0.0.1:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
