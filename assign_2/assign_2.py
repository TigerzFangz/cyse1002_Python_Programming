#  Written by Matthew Badzik on 29/09/2025
#  The program will loop from 1 to 99 skipping every other number to reduce cycles.
#  It will print all odd numbers except for 7, 11, and 13.

number = 1
while number < 100:
    if number != 7 and number != 11 and number != 13:
        print(number)
    number += 2