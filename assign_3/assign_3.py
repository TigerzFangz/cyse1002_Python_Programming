#  Written by Matthew Badzik on 29/09/2025
#  The program will select a random number and ask the user to guess it in 5 attempts.
#  The program will give feedback if the user enters a number that is too low or too high.
#  The program will give feedback if the user enters something other than an integer.
#  The program will give feedback if the user picks a number that is lower than 1 or higher than 20.

import random                                   ##  Import the 'random' library

attempts = 0
secret_number = random.randint(1, 20)           ##  Select a random number from 1 to 20 inclusively

print("I am thinking of a number from 1 to 20.\nI will give you 5 tries to guess it.")                  ##  Setup the game
while attempts < 5:                                                                                     ##  Run while fewer than 5 attempts
    guess = input(f"You have {5 - attempts} tries left.\nWhat is your guess? ")                         ##  Ask for user input
    try:                                                                                                ##  Test if input is an integer and report the error to the user
        int(guess)
    except:
        print("\nI am sorry, but the secret number is an integer.\nPlease guess a whole number only")
        continue
    if int(guess) < 1:                                                                                  ##  Check if the guess is out of lower bounds
        print("\nThat number is below 1 so I won't count that one.")
        continue
    elif int(guess) > 20:                                                                               ##  Check if the guess is out of upper bounds
        print("\nThat number is above 20 so I won't count that one.")
        continue
    if int(guess) < secret_number:                                                                      ##  Check if the guess is too low
        print("\nYour guess is too low.")
    elif int(guess) > secret_number:                                                                    ##  Check if the guess is too high
        print("\nYour guess is to high.")
    else:
        print("\nCongratulations!  You guessed the secret number!")                                     ##  If the guess is not too high or too low then congratulate the user for guessing correctly and end the game
        break
    attempts += 1                                                                                       ##  Increment the iteration variable
    if attempts == 5:                                                                                   ##  If the user fails to guess the number in 5 attempts, then tell them that the game is over and tell them the number
        print(f"\nI am sorry, but you have used up all of your guesses. The secret number was {secret_number}.")