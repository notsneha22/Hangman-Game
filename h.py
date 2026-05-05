word = "hangman"
display = ["_"] * len(word)
lives = 6
guessed_letters = []
print("Welcome to Hangman!")

while lives > 0 and "_" in display:
    print("\nWord:", " ".join(display))
    guess = input("Enter a letter: ").lower()
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        lives -= 1
        print("Wrong guess! Lives left:", lives)
    if "_" not in display:
        print("You win ")
    else:
        print("You lose !! The word was:", word)