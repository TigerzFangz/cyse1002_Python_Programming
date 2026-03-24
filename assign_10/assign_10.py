#  Written by Matthew Badzik on 2025/11/13
#  A program to count the number of vowels used in a string

# Custom function to count vowels and print the results
def vowel_count(input):
    vowels = {"a":0, "e":0, "i":0, "o":0, "u":0,}   # List of vowels
    count = 0
    input = input.lower()                           # Convert the input all to lower case for matching

    # Loop through the input string
    for i in input:
        if i in vowels:     # Check if the character is a vowel
            count += 1      # Increase the total counter
            vowels[i] += 1  # Increase the counter for the individual vowel

    print("The following vowels appeared in your string:")
    for j in vowels:        # Loop through all vowels to see if they were in the string
        if vowels[j] != 0:  # If the vowel did not appear, skip it
            print(f"'{j.upper()}' appeared {vowels[j]} times.")     # If the vowel did appear, print it and how many times it appeared
    print(f"There are a total of {count} vowels in your string.")   # Print the total count of all vowels


user_input = input("Please enter a string: ")       # Get an input string from the user
vowel_count(user_input)                             # Call the counting function