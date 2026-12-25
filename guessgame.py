import json
import os
import random

STATS_FILE = "guess_stats.json"


def load_stats() -> dict:
    if os.path.exists(STATS_FILE):
        with open(STATS_FILE, "r") as f:
            return json.load(f)
    return {"games_played": 0, "best_attempts": None}


def save_stats(stats: dict) -> None:
    with open(STATS_FILE, "w") as f:
        json.dump(stats, f, indent=2)


def play_round(low: int, high: int) -> int:
    target = random.randint(low, high)
    attempts = 0

    print(f"\nGuess a number between {low} and {high}.")
    while True:
        try:
            guess = int(input("Your guess: ").strip())
        except ValueError:
            print("Enter a valid integer.")
            continue

        attempts += 1

        if guess < target:
            print("Higher.")
        elif guess > target:
            print("Lower.")
        else:
            print(f"Correct! You got it in {attempts} attempts.")
            return attempts


def main() -> None:
    stats = load_stats()

    while True:
        attempts = play_round(1, 100)
        stats["games_played"] += 1

        if stats["best_attempts"] is None or attempts < stats["best_attempts"]:
            stats["best_attempts"] = attempts
            print("New best score!")

        save_stats(stats)
        print(f"Games played: {stats['games_played']} | Best: {stats['best_attempts']}")

        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            break

    print("Thanks for playing.")


if __name__ == "__main__":
    main()