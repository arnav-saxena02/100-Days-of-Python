import random
from hangman_words import word_list
from hangman_art import logo, stages

lives = 6


print(logo)

chosen_word = random.choice(word_list)

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print("Word to guess: " + placeholder)

game_over = False
guessed_letters = []

while not game_over:

    print(f"****************************{lives}/6 LIVES LEFT****************************")
    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or guess not in "abcdefghijklmnopqrstuvwxyz":
        print("Enter one letter from a to z.")
        continue
    if guess in guessed_letters:
        print("You have already guessed this letter.")
        continue
    guessed_letters.append(guess)

    display = ""
    for letter in chosen_word:
        if letter in guessed_letters:
            display += letter
        else:
            display += "_"

    if guess not in chosen_word:
        print(f"you chose {guess}, that's not in the word. You lose a life")
        lives -= 1

        if lives == 0:
            game_over = True

            print(f"***********************YOU LOSE**********************")
            print(f"The correct word was: {chosen_word}")

    if "_" not in display:
        game_over = True
        print("****************************YOU WIN****************************")

    print(stages[lives])

    print("Word to guess: " + display)
