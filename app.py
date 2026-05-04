from rpg_study import StudyEngine


def main() -> None:
    print("🎮 A+ Core 1 RPG Study App")
    username = input("Enter your adventurer name: ").strip() or "PlayerOne"
    engine = StudyEngine(username)

    while True:
        print("\n=== Main Menu ===")
        print("1. Start Quiz Battle (5 questions)")
        print("2. View Profile")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            engine.play_quiz_battle(5)
        elif choice == "2":
            engine.print_profile()
        elif choice == "3":
            print("Good luck on your A+ Core 1 exam quest! 👋")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
