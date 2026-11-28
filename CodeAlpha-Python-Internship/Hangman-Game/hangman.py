import random

words = ["python", "computer", "programming", "developer", "keyboard"]

secret_word = random.choice(words)
guessed_letters = []
incorrect_guesses = 0
max_incorrect_guesses = 6

print("================================")
print("       🎮 HANGMAN GAME")
print("================================")
print("Guess the hidden word!")
print(f"You have {max_incorrect_guesses} incorrect guesses.\n")

while incorrect_guesses < max_incorrect_guesses:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)

    if all(letter in guessed_letters for letter in secret_word):
        print("\n🎉 Congratulations! You guessed the word!")
        print("The word was:", secret_word)
        break

    guess = input("\nEnter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter one valid letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("✅ Correct guess!")
    else:
        incorrect_guesses += 1
        print("❌ Wrong guess!")
        print(f"Incorrect guesses: {incorrect_guesses}/{max_incorrect_guesses}")

else:
    print("\n💀 Game Over!")
    print("The word was:", secret_word)

print("\nThanks for playing! 🎮")