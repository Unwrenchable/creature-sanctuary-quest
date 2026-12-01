# Browser → Terminal Learning Curve

## Goal

Don’t throw beginners into a blank terminal on day one.  
Start in the **browser Quest Hub**, then **earn** terminal skills in the Terminal Dojo.

## How to start (one step)

```bash
python start_quest.py
```

Windows: double-click `start_quest.bat`.

Install deps once if needed: `python -m pip install -r requirements.txt`

## Ramp

| Phase | Surface | Terminal? |
| ----- | ------- | --------- |
| World Builder | Browser form → `my_world.json` | No |
| Mechanics Playground | Click Care/Rest/Train | No |
| Stage 1 Code Lab | Browser editor + auto-checks | No |
| Terminal Dojo belts 1–5 | Guided real commands | Yes, gradually |
| Stages 2–6 | Folders + your own commands | Yes |

## Why this works

1. **Motivation first** — invent a world and play the rules.
2. **Code second** — write functions where Run Checks is one button.
3. **Terminal third** — same checks, but *they* type `python` and `pytest`.
4. **Independence** — later stages assume Dojo belts are done.

## Teacher tip

On Chromebooks without local Python, run `start_quest.py` on a teacher machine / lab PC and share `http://TEACHER_IP:5000` so the class stays browser-based until Terminal Dojo day.
