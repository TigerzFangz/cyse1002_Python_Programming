#  Written by Matthew Badzik on 2025/11/03
#  A script to print muliplication tables for a set of user entered numbers

user_input = input("Please enter a series of numbers separated by commas: ")    # Gets a list of numbers from the user
user_input = user_input.replace(" ", "")                # Removes any spaces
user_input = user_input.split(",")                      # Splits the string into a list
for i in user_input:                                    # Loops through the list to perform operations on each element
    if len(user_input) < 4:                             # Checks to see if the user entered 4 or more values and exits if they did not
        print("You must enter at least 4 numbers.")
        break
    print(f"\nThe Multiplaction Table for {i} is:")     # Prints a header for each table
    for j in range(1, 11):                              # Loops through the table values and multiplies them by the user inputted number
        print(f"{i} x {j} = {float(i) * j}")            # Prints the table