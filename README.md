# Creature Sanctuary Quest: Zero to Full-Stack Python

Build a full-stack Python game from scratch — **your theme, shared skills**.

Start by inventing a world (pizza empire, space crew, skate park, creature sanctuary, or something brand new). Every later stage upgrades the **same engine** so you finish with a real deployed project that still feels like *yours*.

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

Read **[CREATIVE_PATH.md](CREATIVE_PATH.md)** for Core Path vs Creative Path. Inspiration packs live in `demo_world/`.

### Quick Start (Chromebooks, Windows, Mac & Linux)

1. **Codespaces:** green **Code** → **Codespaces** → create.
2. **Local:**

```bash
pip install -r requirements.txt
```

3. **Invent your world (Stage 0):** edit root `my_world.json` (or copy a file from `demo_world/`).

```bash
pytest stage_0_invent_your_world/test_stage_0.py -s
```

4. **Stage 1:**

```bash
python stage_1_terminal_pet/starter.py
pytest stage_1_terminal_pet/test_stage_1.py -s
```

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

### Bootstrap

```bash
python bootstrap.py
python bootstrap.py --out ../creature-sanctuary-quest-copy
```

### Web Stages

```bash
python stage_3_web_portal/starter.py
```

Deploy guide: [`stage_5_live_fullstack/DEPLOY.md`](stage_5_live_fullstack/DEPLOY.md)

### AI Tutor

`TUTOR_RULES.md` + `.github/copilot-instructions.md` tell helpers to coach in **your** world's words and never dump full `# TODO:` solutions.

### Tips

- Core Path keeps the engine upgradeable across stages.
- Creative Path is where your personality lives — pytest will not punish weird ideas.
- Peek at `solution/` only as a last resort.
