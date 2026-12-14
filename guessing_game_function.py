import random

def play_game():
    secret = random.randint(1, 10)
    guess = 0
    while guess != secret:
        try:
            guess = int(input("Guess a number between 1 and 10: "))
        except ValueError:
            print("Please enter a number")
            continue
        if guess < secret:
            print("Too low")
        elif guess > secret:
            print("Too high")
    print(f"Correct! The number was {secret}")

play_game()