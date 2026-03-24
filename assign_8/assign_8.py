#  Written by Matthew Badzik on 2025/11/03
#  A script to sort a list of user provided numbers and find the largest and smallest numbers

num_list = []       # Initialize an empty list

print("Enter 10 numbers one at a time.")
for i in range(10):     # Loops 10 times and asks the user to input a number.  Adds user input to the list.
    user_input = input(f"Please input number {i + 1}: ")
    num_list.append(int(user_input))
print(f"The numbers that you entered are: {num_list}")      # Print the completed list
num_list.sort()                                             # Sorts the list in ascending order
print(f"The largest number is: {num_list[0]}")              # Prints the largest value
print(f"The smallest number is: {num_list[9]}")             # Prints the smallest value
print(f"The numbers in ascending order are: {num_list}")    # Prints the ascending order list
num_list.sort(reverse = True)                               # Reverses the list to descending order
print(f"The numbers in descending order are: {num_list}")   # Prints the descending order list