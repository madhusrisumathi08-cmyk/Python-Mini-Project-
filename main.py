
import random
import string

# 1. Number Guessing Game
def number_guessing_game():

    print("\n--- NUMBER GUESSING GAME ---")

    secret = random.randint(1, 100)
    attempts = 5
    score = 100

    while attempts > 0:

        try:
            guess = int(input("Enter your guess (1-100): "))

            if guess < 1 or guess > 100:
                print("Enter a number between 1 and 100!")
                continue

            attempts -= 1

            if guess == secret:
                print("Congratulations! Correct!")
                print("Your score:", score)
                return

            elif guess < secret:
                print("Too Low!")

            else:
                print("Too High!")

            score -= 10
            print("Attempts left:", attempts)

        except ValueError:
            print("Please enter a valid number!")

    print("\nGame Over!")
    print("The secret number was:", secret)
    print("Your score:", score)


# 2. Word Frequency Counter
def count_words():

    print("\n--- WORD FREQUENCY COUNTER ---")

    text = input("Enter your text: ")

    # Convert text into lowercase
    text = text.lower()

    # Remove punctuation
    clean_text = ""

    for ch in text:
        if ch not in string.punctuation:
            clean_text += ch

    # Split text into words
    words = clean_text.split()

    if not words:
        print("No words found!")
        return

    # Count word frequency
    counts = {}

    for word in words:
        counts[word] = counts.get(word, 0) + 1

    # Display results
    print("\nTotal words:", len(words))
    print("Unique words:", len(counts))

    print("\n--- WORD FREQUENCY ---")

    sorted_words = sorted(
        counts.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for word, count in sorted_words[:10]:
        print(word, ":", count)


# 3. Main Menu
def main():

    while True:

        print("\n===== MAIN MENU =====")
        print("1. Play Number Guessing Game")
        print("2. Word Frequency Counter")
        print("3. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            count_words()

        elif choice == "3":
            print("\nThank you! Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")


# Start Program
if __name__ == "__main__":
    main()
    
