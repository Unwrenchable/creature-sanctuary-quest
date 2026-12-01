# Creature Sanctuary Quest: Zero to Full-Stack Python

Build a full-stack Python game from scratch — **your theme, shared skills**.

**GitHub is optional.** Most classrooms should start from a zip / USB / Drive folder.

Start by inventing a world (pizza empire, space crew, skate park, creature sanctuary, or something brand new). Every later stage upgrades the **same engine** so you finish with a real project that still feels like *yours*.

### Quest Map

| Stage | Folder | You unlock |
| ----- | ------ | ---------- |
| 0 | `stage_0_invent_your_world` | Invent / remix `my_world.json` (Creative Path starts here) |
| 1 | `stage_1_terminal_pet` | Variables, loops, dictionaries, functions |
| 2 | `stage_2_creature_oop` | Classes, JSON save files, try/except |
| 3 | `stage_3_web_portal` | Flask, Jinja2 templates, Pico.css |
| 4 | `stage_4_multiplayer_db` | SQLite, accounts, leaderboard |
| 5 | `stage_5_live_fullstack` | JSON APIs, live JS, free cloud deploy |
| 6 | `stage_6_ai_creature_chat` | Bonus: chat (offline + free Groq LLM) |

Read **[NO_GITHUB.md](NO_GITHUB.md)** for USB / Drive / LMS setup.  
Read **[CREATIVE_PATH.md](CREATIVE_PATH.md)** for Core Path vs Creative Path.  
Inspiration packs: `demo_world/`.

### Quick Start — Browser Hub (best learning curve)

```bash
python -m pip install -r requirements.txt
python start_quest.py
```

Windows: double-click `start_quest.bat`.  
Your browser opens the **Quest Hub**: World Builder → Playground → Code Lab → Terminal Dojo.

Details: [LEARNING_CURVE.md](LEARNING_CURVE.md) · offline/USB: [NO_GITHUB.md](NO_GITHUB.md)

### Quick Start — No GitHub (recommended for schools)

1. Get the classroom zip from your teacher **or** build it:

```bash
python pack_for_classroom.py
# creates dist/creature-sanctuary-quest-classroom.zip
```

2. Unzip the folder. In a terminal inside it:

```bash
python -m pip install -r requirements.txt
pytest stage_0_invent_your_world/test_stage_0.py -s
python stage_1_terminal_pet/starter.py
```

3. Edit `my_world.json` so the game is *yours* (or copy a pack from `demo_world/`).

One-file recreate (also no git):

```bash
python bootstrap.py --out creature-sanctuary-quest
```

### Optional — GitHub / Codespaces

Only if accounts are allowed: clone or open Codespaces from the repo mirror. Same files either way.

### Run Stage Checks

```bash
pytest stage_0_invent_your_world/test_stage_0.py -s
pytest stage_1_terminal_pet/test_stage_1.py -s
pytest stage_2_creature_oop/test_stage_2.py -s
pytest stage_3_web_portal/test_stage_3.py -s
pytest stage_4_multiplayer_db/test_stage_4.py -s
pytest stage_5_live_fullstack/test_stage_5.py -s
pytest stage_6_ai_creature_chat/test_stage_6.py -s
```

### Web Stages

```bash
python stage_3_web_portal/starter.py
# http://localhost:5000  (or your machine's LAN IP for classmates)
```

Deploy options (including **no GitHub**): [`stage_5_live_fullstack/DEPLOY.md`](stage_5_live_fullstack/DEPLOY.md)

### AI Tutor

`TUTOR_RULES.md` + `.github/copilot-instructions.md` — coach in the student's world words; never dump full `# TODO:` solutions.

### Tips

- Core Path keeps the engine upgradeable across stages.
- Creative Path is where personality lives — pytest will not punish weird ideas.
- Peek at `solution/` only as a last resort.
