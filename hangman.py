import random

# List of secret words
words = ["python", "computer", "college",
         "program", "student", "software"]

# ASCII Hangman stages
hangman_art = [
    """
     +---+
     |   |
         |
         |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
         |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =======
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =======
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =======
    """
]


def display_game(word, guessed, mistakes):
    print(hangman_art[mistakes])

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("Word:", display)
    print("Guessed letters:", " ".join(sorted(guessed)))
    print("Wrong attempts:", mistakes, "/ 6")


def play_game():
    secret_word = random.choice(words)
    guessed_letters = set()
    wrong_attempts = 0
    max_attempts = 6

    print("WELCOME TO HANGMAN GAME!")
    print("Guess the hidden word letter by letter.")

    while wrong_attempts < max_attempts:

        display_game(secret_word, guessed_letters,
                     wrong_attempts)

        if all(letter in guessed_letters
               for letter in secret_word):
            print("\nCONGRATULATIONS! YOU WON!")
            print("The word was:", secret_word)
            return

        guess = input("\nGuess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter!")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_attempts += 1
            print("Wrong guess!")

    display_game(secret_word, guessed_letters, wrong_attempts)

    print("\nGAME OVER! YOU LOST!")
    print("The correct word was:", secret_word)


# Start the game
if __name__ == "__main__":
    play_game()
