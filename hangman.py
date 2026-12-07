
import random

def play_game():

    words = ["python", "computer", "programming",
             "developer", "technology"]

    word = random.choice(words)

    guessed_letters = []
    wrong_guesses = 0
    max_attempts = 6

    print("\n================================")
    print("        WELCOME TO HANGMAN")
    print("================================")

    print("Guess the word one letter at a time.")
    print("You have 6 chances to guess the word.")

    while wrong_guesses < max_attempts:

        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)

        print("Wrong guesses left:",
              max_attempts - wrong_guesses)

        print("Guessed letters:",
              ", ".join(guessed_letters) if guessed_letters else "None")

        guess = input("\nEnter a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet!")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct guess! Good job.")
        else:
            print("Wrong guess! Try again.")
            wrong_guesses += 1

        if all(letter in guessed_letters for letter in word):
            print("\n================================")
            print("       CONGRATULATIONS!")
            print("          YOU WON!")
            print("================================")
            print("The correct word was:", word)
            break

    else:
        print("\n================================")
        print("           GAME OVER!")
        print("================================")
        print("The correct word was:", word)

    print("\nThanks for playing Hangman!")


while True:

    play_game()

    choice = input("\nDo you want to play again? (yes/no): ").lower().strip()

    if choice != "yes":
        print("Thank you for playing!")
        break
