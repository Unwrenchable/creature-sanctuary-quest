"""Stage 2: Multi-Creature Sanctuary with OOP & JSON Persistence."""
import json
from pathlib import Path

SAVE_FILE = Path(__file__).parent / "save_data.json"


class Creature:
    """Represents a single creature in the sanctuary."""

    def __init__(self, name: str, species: str, hunger: int = 50, energy: int = 50, xp: int = 0):
        # TODO 1: Store name, species, hunger, energy, and xp as self attributes.
        # Example shape (different theme): self.fuel = fuel
        pass

    @property
    def level(self) -> int:
        """Calculate level dynamically (Level 1 at 0 XP, Level 2 at 100 XP, etc.)."""
        return (self.xp // 100) + 1

    def feed(self) -> None:
        """Same rules as Stage 1 — hunger down, XP up."""
        self.hunger = max(0, self.hunger - 20)
        self.xp += 10

    def rest(self) -> None:
        """Same rules as Stage 1 — energy up, hunger up a little."""
        self.energy = min(100, self.energy + 25)
        self.hunger = min(100, self.hunger + 10)

    def train(self) -> bool:
        """Train if energy allows. Returns True when training succeeded."""
        if self.energy >= 20:
            self.energy -= 20
            self.hunger = min(100, self.hunger + 15)
            self.xp += 30
            return True
        return False

    def battle(self, opponent: "Creature") -> bool:
        """Friendly spar between two creatures. Returns True if battle happened."""
        # TODO 2: Require both self.energy >= 25 and opponent.energy >= 25.
        # If both have enough energy: subtract 25 energy and add 40 xp to BOTH creatures, then return True.
        # Otherwise return False.
        return False

    def to_dict(self) -> dict:
        """Convert this Creature object into a JSON-friendly dictionary."""
        # TODO 3a: Return a dictionary with name, species, hunger, energy, and xp.
        pass

    @classmethod
    def from_dict(cls, data: dict) -> "Creature":
        """Rebuild a Creature object from a saved dictionary."""
        # TODO 3b: Return cls(...) using the values inside `data`.
        pass

    def status_line(self) -> str:
        return (
            f"🐾 {self.name} the {self.species} | "
            f"Lvl {self.level} | 🍖 {self.hunger} | ⚡ {self.energy} | ⭐ {self.xp}"
        )


def save_sanctuary(creatures: list[Creature], filepath: Path = SAVE_FILE) -> None:
    """Save a list of Creature objects to a JSON file."""
    # TODO 4a: Convert all creatures using [c.to_dict() for c in creatures]
    # and write them to `filepath` using json.dump(..., indent=2).
    pass


def load_sanctuary(filepath: Path = SAVE_FILE) -> list[Creature]:
    """Load creatures from JSON, returning an empty list if no save exists yet."""
    # TODO 4b: Use try / except FileNotFoundError to read `filepath` with json.load()
    # and convert each dictionary back with Creature.from_dict(item).
    return []


def _pick_creature(team: list[Creature], prompt: str) -> Creature | None:
    if not team:
        print("⚠️ No creatures yet — hatch one first!")
        return None
    for i, pet in enumerate(team, start=1):
        print(f"  [{i}] {pet.status_line()}")
    raw = input(prompt).strip()
    try:
        index = int(raw) - 1
    except ValueError:
        print("❓ Please type a number.")
        return None
    if 0 <= index < len(team):
        return team[index]
    print("❓ That creature number doesn't exist.")
    return None


def game_loop() -> None:
    """Interactive multi-creature sanctuary (uses your TODOs once they work)."""
    print("=" * 52)
    print("🧬 Virtual Creature Sanctuary — Stage 2")
    print("   Classes + JSON Save File")
    print("=" * 52)

    try:
        team = load_sanctuary()
    except Exception:
        team = []
        print("⚠️ load_sanctuary isn't ready yet — starting with an empty team.")

    print(f"📂 Loaded {len(team)} creature(s) from save file.")

    while True:
        print("\nMenu: [1] Hatch  [2] List  [3] Feed  [4] Rest  [5] Train  [6] Battle  [7] Save  [8] Quit")
        choice = input("> ").strip()

        if choice == "1":
            name = input("Creature name: ").strip() or "Blaze"
            species = input("Species (Dragon/Fox/Slime/Phoenix/Turtle): ").strip() or "Dragon"
            try:
                team.append(Creature(name, species))
                print(f"🥚 Hatched {name} the {species}!")
            except Exception as exc:
                print(f"⚠️ Finish TODO 1 first! ({exc})")

        elif choice == "2":
            if not team:
                print("🥚 Your sanctuary is empty. Hatch a creature!")
            else:
                for pet in team:
                    print(pet.status_line())

        elif choice == "3":
            pet = _pick_creature(team, "Feed which #? ")
            if pet:
                pet.feed()
                print(f"🍎 {pet.name} enjoyed a snack!")

        elif choice == "4":
            pet = _pick_creature(team, "Rest which #? ")
            if pet:
                pet.rest()
                print(f"💤 {pet.name} took a nap.")

        elif choice == "5":
            pet = _pick_creature(team, "Train which #? ")
            if pet:
                if pet.train():
                    print(f"💪 {pet.name} trained hard! Now Level {pet.level}.")
                else:
                    print(f"💤 {pet.name} is too tired to train!")

        elif choice == "6":
            if len(team) < 2:
                print("⚔️ Need at least 2 creatures to battle!")
                continue
            print("Choose fighter A:")
            a = _pick_creature(team, "Fighter A #? ")
            print("Choose fighter B:")
            b = _pick_creature(team, "Fighter B #? ")
            if a and b and a is not b:
                if a.battle(b):
                    print(f"⚔️ {a.name} vs {b.name} — both gained XP!")
                else:
                    print("😴 One (or both) creatures are too tired to battle.")
            elif a is b:
                print("❓ A creature can't battle itself!")

        elif choice == "7":
            try:
                save_sanctuary(team)
                print(f"💾 Saved {len(team)} creature(s) to {SAVE_FILE.name}!")
            except Exception as exc:
                print(f"⚠️ Finish TODOs 3–4 before saving! ({exc})")

        elif choice == "8":
            try:
                save_sanctuary(team)
                print("💾 Progress auto-saved. See you next time, Keeper!")
            except Exception:
                print("👋 Bye! (Save skipped — finish TODOs 3–4 to keep progress.)")
            break

        else:
            print("❓ Pick a number from 1–8.")


if __name__ == "__main__":
    game_loop()
