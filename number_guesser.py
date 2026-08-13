import random

# Get the lower and upper bounds from the user.
low = int(input("Enter the lower bound: "))
high = int(input("Enter the upper bound: "))

# Generate a random number within the selected range.
number = random.randint(low, high)

# Track the number of guesses made.
guesses = 0

# Determine the number of allowed attempts based on range size.
if high - low < 20:
    attempts = 5
elif high - low < 50:
    attempts = 10
else:
    attempts = 15

# Main game loop: ask the player to guess until they win or run out of attempts.
while True:
    guess = int(input(f"Guess a number between {low} and {high}: "))

    # Increment guess counter and compute remaining attempts.
    guesses += 1
    attempts_left = attempts - guesses

    # Provide feedback on the guess.
    if guess > number:
        print("Too high! Try again.")
        print(f"You are left with {attempts_left} attempts.")
    elif guess < number:
        print("Too low! Try again.")
        print(f"You are left with {attempts_left} attempts.")
    else:
        print(f"Congratulations! You guessed the correct number in {guesses} attempts.")
        break

    # If the player has used all allowed attempts, end the game.
    if attempts_left == 0:
        print(f"Sorry, you've exceeded the maximum number of attempts. The correct number was {number}.")
        break
 
