import random
toGuess = random.randint(1, 10)
print(toGuess)
guess = 1
while guess != 0:
    guess = input("Guess a number between 1 and 10: ")
    guess = int(guess)
    if guess == toGuess:
        print("You guessed right!")
    else:
        print("You're wrong!")


