# Written by Matthew Badzik on 2025/12/03
# This is a program to check the complexity of a password while using functions and error handling.

# Custom function to check the complexity of a password
def check_password(pwd):
    # Variable declarations
    error_msg = ""
    has_upper = False
    has_lower = False
    has_special = False
    has_space = False
    has_number = False
    # Checks if password is at least
    if len(pwd) < 10:
        error_msg = "Password must be 10 characters or longer."
        return error_msg
    # Iterates through the password character by character to check for required values.
    for i in pwd:
        if i.isupper():      # Checks if the selected character is upper case and changes the switch to True if it is.
            has_upper = True
        elif i.islower():    # Checks if the selected character is lower case and changes the switch to True if it is.
            has_lower = True
        if not i.isalnum():  # Checks if the selected character is not a number or letter.  The intention is that the only remaining character set must be a special character.  Changes the switch to True if it is.
            has_special = True
        if i.isspace():      # Checks if the selected character is a space and changes the switch to True if it is.
            has_space = True
        if i.isnumeric():    # Checks if the selected character is a number and changes the switch to True if it is.
            has_number = True
    # Checks for errors
    if has_upper == False:
        error_msg = "Password must contain an upper case character."
    elif has_lower == False:
        error_msg = "Password must contain a lower case character."
    elif has_special == False:
        error_msg = "Password must contain a special character."
    elif has_space == True:
        error_msg = "Password cannot contain any spaces."
    elif has_number == False:
        error_msg = "Password must contain a number."
    if has_upper == True and has_lower == True and has_special == True and has_space == False and has_number == True:
        return "OK"
    else:
        return error_msg

# Main Program
print("Please enter a password.  It must be longer than 10 characters and spaces are not allowed.\nYour password must have at least one upper case character, one lower case character, one number, and one special character.\nPress 'Ctrl + C' to exit.")
while True:
    try:
        user_input = input("Please enter a password to check: ")
        if user_input == "":    # Added to create a ValueError if the user does not enter a password
            raise ValueError
    except ValueError:          # I do not believe that this error will ever be thrown on its own from direct user input
        print("ERROR: You must enter a password to be checked.")
    except KeyboardInterrupt:
        print("Thank you. Good bye.")
        break
    else:
        result = check_password(user_input)

        if result == "OK":
            print("Password Accepted")
            break
        else:
            print(f"ERROR: {result}")
    