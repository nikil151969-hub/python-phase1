#guessing game
import random

secret = random.randint(1, 10)
while True:
    guess = int(input("Guess a number (1, 10): "))
    if guess == secret:
        print("correct") 
        break
    elif guess < secret:
        print("Too low")
    else:
        print("Too high")

#guessing game 2
import random

secret = random.randint(1, 10)
count = 0
while True:
    guess = int(input("guess a number (1 to 10): "))
    count = count + 1
    if guess == secret:
        print("Correct! you took", count, "guesses")
        break
    elif guess < secret:
        print("too low")
    else:
        print("too high")