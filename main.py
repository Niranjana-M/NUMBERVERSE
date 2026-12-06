# Project 02: Number Guessing Game and Word Counter

import random
import string
from collections import Counter

print("========================================")
print("   NUMBER GUESSING GAME & WORD COUNTER")
print("========================================")
# Function to generate a random secret number
def generate_number():
    return random.randint(1, 100)
# Function to play the number guessing game
def play_game():

    secret_number = generate_number()

    attempts = 0
    max_attempts = 7

    print("\n================================")
    print("       NUMBER GUESSING GAME")
    print("================================")

    print("I have selected a number between 1 and 100.")
    print("You have", max_attempts, "attempts to guess it.")

    while attempts < max_attempts:

        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret_number:

                print("\nCongratulations! You guessed correctly!")
                print("Attempts used:", attempts)

                score = max(0, 100 - (attempts - 1) * 10)

                print("Your score:", score)

                return score

            elif guess > secret_number:

                print("Too high! Try again.")

            else:

                print("Too low! Try again.")

            print("Attempts remaining:", max_attempts - attempts)

        except ValueError:

            print("Invalid input! Please enter a whole number.")

    print("\nGame Over!")
    print("The correct number was:", secret_number)
    print("Your score: 0")

    return 0
# Function to play the number guessing game
def play_game(best_score):

    while True:

        secret_number = generate_number()

        attempts = 0
        max_attempts = 7

        print("\n================================")
        print("       NUMBER GUESSING GAME")
        print("================================")

        print("I have selected a number between 1 and 100.")
        print("You have", max_attempts, "attempts to guess it.")

        score = 0

        while attempts < max_attempts:

            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

                attempts += 1

                if guess == secret_number:

                    print("\nCongratulations! You guessed correctly!")

                    score = max(0, 100 - (attempts - 1) * 10)

                    print("Attempts used:", attempts)
                    print("Your score:", score)

                    break

                elif guess > secret_number:
                    print("Too high! Try again.")

                else:
                    print("Too low! Try again.")

                print("Attempts remaining:", max_attempts - attempts)

            except ValueError:
                print("Invalid input! Please enter a whole number.")

        if attempts == max_attempts and score == 0:
            print("\nGame Over!")
            print("The correct number was:", secret_number)
            print("Your score: 0")

        if score > best_score:
            best_score = score
            print("New Best Score!")

        print("Best Score:", best_score)

        replay = input("\nDo you want to play again? (y/n): ").lower()

        if replay != "y":
            break

    return best_score

# Function to count words in a text file
def count_words(path):

    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("File not found:", path)
        return None

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Split text into individual words
    words = text.split()

    # Count word frequency
    word_counts = Counter(words)

    return word_counts
# Function to display word counting results
def display_word_count():

    print("\n================================")
    print("          WORD COUNTER")
    print("================================")

    file_path = input("Enter file name (example: sample.txt): ")

    counts = count_words(file_path)

    if counts is None:
        return

    total_words = sum(counts.values())
    unique_words = len(counts)

    print("\nTotal words:", total_words)
    print("Unique words:", unique_words)

    print("\nMost Frequently Used Words")
    print("--------------------------------")
    print(f"{'Word':<15}{'Count':>5}")
    print("--------------------------------")

    if not counts:
        print("The file is empty.")
    else:
        for word, frequency in counts.most_common(10):
            print(f"{word:<15}{frequency:>5}")
# Main function
def main():

    best_score = 0

    while True:

        print("\n========================================")
        print("       PYTHON PROJECT 02")
        print("========================================")

        print("1. Play Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ")

        if choice == "1":

            best_score = play_game(best_score)

        elif choice == "2":

            display_word_count()

        elif choice == "3":

            print("\nThank you for using the program!")
            print("Goodbye!")
            break

        else:

            print("\nInvalid choice! Please select 1, 2, or 3.")


# Start the program
if __name__ == "__main__":
    main()