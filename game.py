import random

number_to_guess = random.randint(1, 50)
max_guesses = 3
guesses_left = max_guesses

print(f"You have {max_guesses} guesses to find the secret number between 1 and 50!")

while guesses_left > 0:
    try:
        guess = int(input(f"Guess a number between 1 and 50 (guesses left: {guesses_left}): "))
    except ValueError:
        print("Please enter a valid integer.")
        continue

    guesses_left -= 1

    if guess > number_to_guess:
        print("Too high!")
    elif guess < number_to_guess:
        print("Too low!")
    else:
        print("You got it!")
        break

if guesses_left == 0:
    print(f"Boo! Game over! You ran out of guesses. The secret number was {number_to_guess}.")