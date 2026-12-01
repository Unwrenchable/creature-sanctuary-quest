# 🥚 Stage 1: Hatch Your First Digital Creature!

Welcome, Sanctuary Keeper! Before we build websites and multiplayer leaderboards, every great game starts with pure logic inside the terminal.

In this stage you will teach Python how to remember a creature, feed it, rest it, and train it — using **variables**, **dictionaries**, **functions**, **if/elif/else**, and a **while** game loop.

### 🎯 Your Quest Objectives

Open `starter.py` and complete the 4 `# TODO:` missions:

1. **Create Your Creature (`create_creature`):** Return a dictionary holding your pet's `"name"`, `"species"`, `"hunger"` (`50`), `"energy"` (`50`), and `"xp"` (`0`).
2. **Feed Your Creature (`feed_creature`):** Decrease `"hunger"` by `20` (don't let it drop below `0`!) and increase `"xp"` by `10`.
3. **Rest Your Creature (`rest_creature`):** Increase `"energy"` by `25` (cap it at `100`!) and increase `"hunger"` by `10`.
4. **Train Your Creature (`train_creature`):** If `"energy"` is at least `20`, reduce `"energy"` by `20`, increase `"hunger"` by `15`, and reward `+30` `"xp"`. Otherwise, print that your creature is too tired!

### 🧠 Why This Matters

These same stats (`hunger`, `energy`, `xp`) follow you through **every later stage**. Stage 2 wraps them in a class. Stage 3 shows them on a website. Stage 4 stores them in a database. Stage 5 updates them live with JavaScript. Nail Stage 1 and the whole quest gets easier!

### ▶️ How to Play & Test

Run your game in the terminal:

```bash
python stage_1_terminal_pet/starter.py
```

Check if you unlocked Stage 2:

```bash
pytest stage_1_terminal_pet/test_stage_1.py -s
```

### 🏆 Rank Reward

Pass the tests to unlock: **Apprentice Creature Keeper** → Stage 2!
