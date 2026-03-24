#  Written by Matthew Badzik on 06/10/2025
#  This is a password complexity checking progarm.
#  It will check the user's selected password to ensure that it meets minimimum complexity requirements.
#  The requirements are minimum of 10 characters, no spaces, and at least one each of the following: Upper Case Letter, Lower Case Letter, Number, and Special Character.

good_password = False

print("Please enter a password.  It must be longer than 10 characters and spaces are not allowed.\nYour password must have at least one upper case character, on lower case character, one number, and one special character.")
while not good_password:
    user_password = input("\nPlease enter a new password to check: ")
    has_space = False
    has_lower = False
    has_upper = False
    has_number = False
    has_special = False
    iteration = 0

    # Iterates through the password character by character to check for required values.
    while iteration < len(user_password):
        if user_password[iteration].isupper():      # Checks if the selected character is upper case and changes the switch to True if it is.
            has_upper = True
        elif user_password[iteration].islower():    # Checks if the selected character is lower case and changes the switch to True if it is.
            has_lower = True
        if not user_password[iteration].isalnum():  # Checks if the selected character is not a number or letter.  The intention is that the only remaining character set must be a special character.  Changes the switch to True if it is.
            has_special = True
        if user_password[iteration].isspace():      # Checks if the selected character is a space and changes the switch to True if it is.
            has_space = True
        if user_password[iteration].isnumeric():    # Checks if the selected character is a number and changes the switch to True if it is.
            has_number = True
        iteration += 1

    # Error outputs to the user in the event that their password does not meet the requirements.  All errors will be displayed to the user so that they can address them simultaneously.
    if len(user_password) < 10:
        print("Your password must be 10 characters or longer.")
    if has_space == True:
        print("Your password must not contaian spaces.")
    if has_lower == False:
        print("Your password must contain at least one lower case caracter.")
    if has_upper == False:
        print("Your password must contain at least one upper case character.")
    if has_number == False:
        print("Your password must contain a number.")
    if has_special == False:
        print("Your password must contain at least one special character.")
    if len(user_password) >= 10 and has_upper == True and has_lower == True and has_number == True and has_special == True and has_space == False:
        good_password = True
        print("Congratulations!  Your password is strong!")