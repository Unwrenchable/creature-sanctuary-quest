# 🧬 Stage 2: Build a Creature Factory & Save File!

In Stage 1, managing one dictionary worked great — but what if you want a whole **team** of creatures, and you don't want them to vanish when you close the terminal?

Enter **Classes (Object-Oriented Programming)** and **JSON Save Files**!

### 🎯 Your Quest Objectives

Open `starter.py` and complete the 4 `# TODO:` missions:

1. **Upgrade to a `Creature` Class:** Store `name`, `species`, `hunger`, `energy`, `xp`, and use the built-in `level` property (every `100` XP = `+1` level!).
2. **Add Battle Logic (`battle`):** Let two creatures have a friendly spar! Both need at least `25` energy. Both gain `+40` XP and lose `25` energy.
3. **Serialize Data (`to_dict` & `from_dict`):** Convert a `Creature` object into a plain dictionary so Python's `json` module can write it to disk — and rebuild it back into a `Creature` when loading!
4. **Save & Load Sanctuary (`save_sanctuary` / `load_sanctuary`):** Write your list of creatures to `save_data.json` and safely handle missing files with `try/except FileNotFoundError`.

### 🧠 Why This Matters

Stage 3's website will load this same JSON save. Stage 4 replaces JSON with a real database — but the `Creature` ideas (methods + stats) stay forever. You're building the brain of the game!

### ▶️ How to Play & Test

```bash
python stage_2_creature_oop/starter.py
pytest stage_2_creature_oop/test_stage_2.py -s
```

### 🏆 Rank Reward

Pass the tests to unlock: **Sanctuary Architect** → Stage 3 (Web Portal)!
