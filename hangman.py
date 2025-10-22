import random
words = ["python","java", "tiger", "powerbi", "apple","brinda"]
print("Welcome to Hangman Game!")
print("Try to guess the word one letter at a time.")
print("You have 6 chances. Let's start!\n")
while True:
    word = random.choice(words)
    guessed = [] 
    attempts = 6 
    while attempts > 0:
        display = ""
        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "        
        print("\nWord:", display.strip())
        print("Guessed letters:", " ".join(guessed) if guessed else "None")
        print("Chances left:", attempts)
        guess = input("Enter a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter only.\n")
            continue
        if guess in guessed:
            print("You already guessed that letter!\n")
            continue
        guessed.append(guess)
        if guess in word: 
            print(f"Good job! '{guess}' is in the word.\n")
        else:
            print(f"Oops! '{guess}' is not in the word.\n")
            attempts -= 1
        if all(letter in guessed for letter in word):
            print("You won! The word was:", word)
            break
    else:
        print("Game Over! You ran out of guesses.")
        print("The word was:", word)
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing Hangman! Goodbye!")
        break
