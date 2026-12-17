import random
number = random.randint(1, 10)
print("Guess a number between 1 and 10")
guess = 0
while guess != number:
    guess = int(input("Enter your guess: "))
    if guess > number:
        print("Too High!")
    elif guess < number:
        print("Too Low!")
print("Congratulations! You Won!")