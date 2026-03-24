#  Written by Matthew Badzik on 2025/10/30
#  A simple script that prints out the actionable methods for the 'list' data type without printing the dunder methods that are built into Python

data = ["David", 12, True, (1, 2), 3.14]    # Random data set

methods = dir(data)                         # Fetch the methods for the list data type and assign it to a variable
start = methods.index("append")             # Locate the index of the first non-dunder method (contains no '__')
print(methods[start:])                      # Print the list of methods