# Written by Matthew Badzik on 2025/12/08 for the final exam for CYSE 1002
# The task that I am solving is #1
# This program will play a number guessing game with the user

import random

def guess_game():
    secret = random.randint(1,20)
    iteration = 1

    print("I am thinking of a number between 1 and 20.  You have 5 chances to guess what it is.")
    while iteration <= 5:
        try:
            user_input = int(input("What is your guess?: "))
            if user_input < 1 or user_input > 20:
                raise Exception
        except ValueError:
            print("Invalid input! Please enter a number.")
        except Exception:
            print("Input out of range! Enter a number between 1 and 20.")
        else:
            if user_input < secret:
                print("Too low! Try again.")
            elif user_input > secret:
                print("Too high! Try again.")
            elif user_input == secret:
                print("Congratulations! You guessed it right.")
                break
            iteration += 1
            if iteration > 5:
                print(f"Sorry, you've used all your tries. The number was {secret}.")
    return

guess_game()
