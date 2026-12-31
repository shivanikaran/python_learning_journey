import random

print("Welcome to Word Guessing Game")

words=["python", "machine", "learning", "bridge"]
random_word = random.choice(words)

user_guesses = ""
chances = 6

print("_ " * len(random_word))

while chances > 0:
    wrong_guesses = 0
    for character in random_word:
        if character in user_guesses:
            print(character, end=" ")
        else:
            print("_", end=" ")
            wrong_guesses += 1
    print()

    if wrong_guesses == 0:
        print(f"Congrats you guessed the word: {random_word}")
        break

    guess = input("Enter your guess: ").lower()
    if len(guess) != 1:
        print("Please enter only one letter")
        continue

    user_guesses += guess
    if guess not in random_word:
        chances -= 1
        print(f"wrong guess You have {chances} chances left")
        if chances == 0:
            print("Game Over")
            print(f"The correct word was: {random_word}")