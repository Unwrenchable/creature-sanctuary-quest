"""Automated Quest Verification for Stage 1."""
import sys
from pathlib import Path

# Always import THIS stage's starter.py (never another stage's).
_STAGE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_STAGE_DIR))
sys.modules.pop("starter", None)

from starter import create_creature, feed_creature, rest_creature, train_creature  # noqa: E402


def test_stage_1_complete():
    pet = create_creature("Ember", "Phoenix")
    assert isinstance(pet, dict), "create_creature must return a dictionary!"
    assert pet["name"] == "Ember"
    assert pet["species"] == "Phoenix"
    assert pet["hunger"] == 50
    assert pet["energy"] == 50
    assert pet["xp"] == 0

    feed_creature(pet)
    assert pet["hunger"] == 30, "Feeding should reduce hunger from 50 to 30."
    assert pet["xp"] == 10, "Feeding should award 10 XP."

    # Hunger should never go below 0
    pet["hunger"] = 10
    feed_creature(pet)
    assert pet["hunger"] == 0, "Hunger must not go below 0!"

    pet["hunger"] = 30
    pet["energy"] = 50
    pet["xp"] = 10
    rest_creature(pet)
    assert pet["energy"] == 75, "Resting should increase energy from 50 to 75."
    assert pet["hunger"] == 40, "Resting should increase hunger by 10."

    # Energy should never go above 100
    pet["energy"] = 90
    rest_creature(pet)
    assert pet["energy"] == 100, "Energy must cap at 100!"

    pet["energy"] = 75
    pet["hunger"] = 40
    pet["xp"] = 10
    train_creature(pet)
    assert pet["energy"] == 55, "Training should cost 20 energy."
    assert pet["xp"] == 40, "Training should award 30 XP."

    # Too tired to train
    pet["energy"] = 10
    xp_before = pet["xp"]
    train_creature(pet)
    assert pet["xp"] == xp_before, "Tired creatures should not gain XP from training."
    assert pet["energy"] == 10, "Tired creatures should keep their energy."

    print("\n🎉 QUEST COMPLETE! Rank Up: Apprentice Creature Keeper! Ready for Stage 2!")
