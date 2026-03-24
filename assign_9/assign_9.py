#  Written by Matthew Badzik on 2025/11/03
#  A script to print the odd indexed entries from the provided list

my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

for i in range(len(my_list)):       # Loop cycles through the list and prints odd numbered index values
    if i % 2 != 0:
        print(my_list[i])