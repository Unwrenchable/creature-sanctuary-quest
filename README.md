# 🏰 Creature Sanctuary Quest: Zero to Full-Stack Python

Build your own multiplayer creature-raising web app from scratch — starting with a terminal game and finishing with a live website on the internet!

Every stage upgrades the **same game**. When you finish Stage 5, you own a real full-stack Python project.

### 🗺️ Quest Map

| Stage | Folder | You unlock… |
| ----- | ------ | ----------- |
| 🥚 1 | `stage_1_terminal_pet` | Variables, loops, dictionaries, functions |
| 🧬 2 | `stage_2_creature_oop` | Classes, JSON save files, try/except |
| 🌐 3 | `stage_3_web_portal` | Flask, Jinja2 templates, Pico.css |
| 🗄️ 4 | `stage_4_multiplayer_db` | SQLite, accounts, leaderboard |
| 🚀 5 | `stage_5_live_fullstack` | JSON APIs, live JS, free cloud deploy |
| 🗣️ 6 | `stage_6_ai_creature_chat` | Bonus: creature chat (offline + free Groq LLM) |

### ⚡ Quick Start (Chromebooks, Windows, Mac & Linux)

1. **On a Chromebook or Browser:** Click the green **`<> Code`** button → **`Codespaces`** → **`Create codespace on main`**. Everything installs automatically!
2. **On a Local Dev Machine:**

```bash
pip install -r requirements.txt
```

3. **Begin Stage 1:** Open `stage_1_terminal_pet/MISSION.md` and run:

```bash
python stage_1_terminal_pet/starter.py
```

4. **Check your quest rank:**

```bash
pytest stage_1_terminal_pet/test_stage_1.py -s
```

### 🧪 Run Any Stage Check

```bash
pytest stage_1_terminal_pet/test_stage_1.py -s
pytest stage_2_creature_oop/test_stage_2.py -s
pytest stage_3_web_portal/test_stage_3.py -s
pytest stage_4_multiplayer_db/test_stage_4.py -s
pytest stage_5_live_fullstack/test_stage_5.py -s
pytest stage_6_ai_creature_chat/test_stage_6.py -s
```

### 🛠️ One-Command Bootstrap (teachers / fresh machines)

```bash
python bootstrap.py
# or recreate the whole tree somewhere else:
python bootstrap.py --out ../creature-sanctuary-quest-copy
```

### 🌐 Web Stages (3–6)

```bash
python stage_3_web_portal/starter.py
# then open http://localhost:5000  (Codespaces opens a preview automatically)
```

Stage 5 deploy guide: [`stage_5_live_fullstack/DEPLOY.md`](stage_5_live_fullstack/DEPLOY.md)

### 🧑‍🏫 Using an AI Tutor

This repo includes `TUTOR_RULES.md` and `.github/copilot-instructions.md`. Any AI helper should act like a coach — hints and tiny examples only, **never** full `# TODO:` solutions.

### 📦 Stuck? Peek at `solution/` (last resort!)

Each stage has a `solution/` folder with working reference code. Try the mission yourself first — the "Aha!" moment is the treasure.

### 🎮 Tips for Keepers

- Finish Stage N before opening Stage N+1 — each stage reuses the same creature rules.
- Customize names, species, and emoji after you pass the tests.
- Celebrate every pytest rank-up message. You earned it!
