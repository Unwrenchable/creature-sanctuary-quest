"""Stage 1: Virtual Creature Sanctuary (Terminal Edition)."""


def create_creature(name: str, species: str) -> dict:
    """Create and return a new creature dictionary with starting stats."""
    # TODO 1: Return a dictionary with keys:
    # "name", "species", "hunger" (50), "energy" (50), and "xp" (0)
    pass


def feed_creature(pet: dict) -> dict:
    """Feed the pet to lower hunger and gain a little XP."""
    # TODO 2: Subtract 20 from pet["hunger"] (minimum 0) and add 10 to pet["xp"].
    # Hint: max(0, pet["hunger"] - 20) keeps hunger from going negative!
    return pet


def rest_creature(pet: dict) -> dict:
    """Let the pet nap to restore energy."""
    # TODO 3: Add 25 to pet["energy"] (maximum 100) and add 10 to pet["hunger"].
    # Hint: min(100, pet["energy"] + 25) caps energy at 100!
    return pet


def train_creature(pet: dict) -> dict:
    """Train the pet to earn big XP if it has enough energy."""
    # TODO 4: Check if pet["energy"] >= 20.
    # If yes: subtract 20 energy, add 15 hunger, and add 30 xp.
    # If no: print a message saying the creature is too tired!
    return pet


def show_status(pet: dict) -> None:
    """Display the creature's current stats in the terminal."""
    print(f"\n🐾 {pet['name']} the {pet['species']}")
    print(f"   🍖 Hunger: {pet['hunger']}/100 | ⚡ Energy: {pet['energy']}/100 | ⭐ XP: {pet['xp']}")


def game_loop() -> None:
    """Main interactive game loop."""
    print("=" * 48)
    print("🥚 Welcome to the Virtual Creature Sanctuary!")
    print("   Stage 1 — Terminal Pet Edition")
    print("=" * 48)
    name = input("Name your creature: ").strip() or "Sparky"
    species = input("Choose a species (Dragon, Fox, Slime): ").strip() or "Dragon"

    pet = create_creature(name, species)
    if not pet:
        print("⚠️ Finish TODO 1 in starter.py before playing!")
        return

    print(f"\n✨ {pet['name']} the {pet['species']} hatched! Take good care of them.")

    while True:
        show_status(pet)
        print("\nChoose an action: [1] Feed  [2] Rest  [3] Train  [4] Quit")
        choice = input("> ").strip()

        if choice == "1":
            feed_creature(pet)
            print("🍎 Nom nom! Hunger down, XP up!")
        elif choice == "2":
            rest_creature(pet)
            print("💤 Zzz… energy restored (but hunger crept up a little).")
        elif choice == "3":
            before_xp = pet.get("xp", 0)
            train_creature(pet)
            if pet.get("xp", 0) > before_xp:
                print("💪 Great training session! Big XP boost!")
        elif choice == "4":
            print(f"👋 See you next time, {pet['name']}!")
            print("🎯 When you're ready: pytest stage_1_terminal_pet/test_stage_1.py -s")
            break
        else:
            print("❓ Invalid choice. Pick 1, 2, 3, or 4.")


if __name__ == "__main__":
    game_loop()
