"""Automated Quest Verification for Stage 2."""
import sys
from pathlib import Path

# Always import THIS stage's starter.py (never another stage's).
_STAGE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_STAGE_DIR))
sys.modules.pop("starter", None)

from starter import Creature, load_sanctuary, save_sanctuary  # noqa: E402


def test_stage_2_oop_and_json(tmp_path):
    c1 = Creature("Bolt", "Fox", energy=60, xp=90)
    c2 = Creature("Moss", "Turtle", energy=60, xp=20)

    assert c1.name == "Bolt"
    assert c1.species == "Fox"
    assert c1.hunger == 50
    assert c1.energy == 60
    assert c1.xp == 90
    assert c1.level == 1

    assert c1.battle(c2) is True
    assert c1.energy == 35
    assert c2.energy == 35
    assert c1.xp == 130
    assert c2.xp == 60
    assert c1.level == 2, "At 130 XP, Bolt should reach Level 2!"

    # Not enough energy → battle fails
    tired = Creature("Nap", "Slime", energy=10)
    assert tired.battle(c2) is False
    assert tired.xp == 0

    # Round-trip through dict helpers
    blob = c1.to_dict()
    assert blob["name"] == "Bolt"
    assert blob["xp"] == 130
    rebuilt = Creature.from_dict(blob)
    assert isinstance(rebuilt, Creature)
    assert rebuilt.name == "Bolt"
    assert rebuilt.xp == 130
    assert rebuilt.level == 2

    test_save = tmp_path / "test_save.json"
    save_sanctuary([c1, c2], filepath=test_save)
    assert test_save.exists(), "save_sanctuary should create a JSON file!"

    loaded = load_sanctuary(filepath=test_save)
    assert len(loaded) == 2
    assert isinstance(loaded[0], Creature)
    assert loaded[0].name == "Bolt"
    assert loaded[0].xp == 130
    assert loaded[1].name == "Moss"

    # Verify missing save file returns empty list safely
    assert load_sanctuary(filepath=tmp_path / "missing.json") == []

    print("\n🏆 QUEST COMPLETE! Rank Up: Sanctuary Architect! Ready for Stage 3 (Web Portal)!")
