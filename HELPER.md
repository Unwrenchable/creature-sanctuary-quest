# Helper & reference (students + teachers)

Use this when the adventure’s **Hint** button isn’t enough.  
In the browser Hub, the same cards live under **🛟 Helper**.

## How to get unstuck (order)

1. Read the yellow **Goal** on the current step  
2. Press **💡 Need a hint?** (shows one clue at a time)  
3. Open **Helper** for recipes / terminal commands  
4. Read that stage’s `MISSION.md`  
5. Ask an AI coach (must follow `TUTOR_RULES.md`)  
6. Last resort: peek at `solution/` — then close it and rewrite yourself  

## The three meters

| Engine key | Means | Care/Feed | Rest | Train |
| ---------- | ----- | --------- | ---- | ----- |
| `hunger` (Need) | How empty | −20 (min 0) | +10 | +15 |
| `energy` | Readiness | — | +25 (max 100) | −20 if ≥ 20 |
| `xp` | Progress | +10 | — | +30 |

## Building-block words

- **Variable** = labeled box → `energy = 50`  
- **Dictionary / backpack** = many pockets → `pet["energy"]`  
- **If** = gate → only run when check is true  

## Stage 1 code recipes

```python
def create_creature(name, species):
    return {"name": name, "species": species, "hunger": 50, "energy": 50, "xp": 0}

def feed_creature(pet):
    pet["hunger"] = max(0, pet["hunger"] - 20)
    pet["xp"] += 10
    return pet

def rest_creature(pet):
    pet["energy"] = min(100, pet["energy"] + 25)
    pet["hunger"] = min(100, pet["hunger"] + 10)
    return pet

def train_creature(pet):
    if pet["energy"] >= 20:
        pet["energy"] -= 20
        pet["hunger"] = min(100, pet["hunger"] + 15)
        pet["xp"] += 30
    else:
        print("too tired")
    return pet
```

## Terminal cheat sheet

```bash
python --version
python -m pip install -r requirements.txt
python start_quest.py
python stage_1_terminal_pet/starter.py
pytest stage_1_terminal_pet/test_stage_1.py -s
```

## After the adventure

Folders `stage_2_…` through `stage_6_…` each have:

- `MISSION.md` — Core Path + Creative Path  
- `starter.py` — your TODOs  
- `test_stage_N.py` — rank-up check  
- `solution/` — answer key (last resort)  

## AI coach

Point any assistant at `TUTOR_RULES.md`. It should give hints and tiny *other-theme* examples — not paste finished `# TODO:` solutions.
