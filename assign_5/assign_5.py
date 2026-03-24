#  Written by Matthew Badzik on 2025/10/28
#  This is a simple ATM program that will loop until the user exits.  It allows them to deposit money, withdraw money, or check their balance in addition to exiting.

# Variable declaration
balance = 10000
max_withdraw = 10000
terminate = False
amount = 0
menu_option = False
bad_input = False

# Primary program loop
while not terminate:
    # Variable resets
    amount = 0
    menu_option = False
    bad_input = False

    # User interface initialization
    print("\nWelcome to XYZ Bank.\nPlease select a menu option.\n1. Deposit Money\n2. Withdraw Money\n3. Check Balance\n4. Exit")
    user_input = input("Please Select: ")       # Get user menu selection
    user_input = user_input.strip()             # Remove any leading or trailing spaces
    for i in range(4):                          # Check for valid menu option entry
        if user_input == f"{i + 1}":
            menu_option = True
            break
    if menu_option == False:                    # Return error to user if an invalid option was selected
        print("ERROR:  Invalid Option.")
        continue
    if user_input == "4":                       # Exit the program if the user selects the exit function
        print("Thank you for visiting.  Have a nice day.")
        terminate = True
    elif user_input == "1":                     # Deposit function
        print("How much money would you like to deposit?")
        amount = input("Enter Amount: $")       # Get deposit amount
        amount = amount.replace(",", "")        # Remove commas
        amount = amount.replace(" ", "")        # Remove spaces
        for i in range(len(user_input)):        # Loop through input to confirm no non-numeric characters (decimals allowed)
            if user_input[i].isnumeric() or user_input[i] == ".":
                continue
            else:
                print("ERROR:  Invalid Input!") # Return error to user and set bad_input flag
                bad_input = True
                break
        if bad_input == True:                   # Skip remaining loop if the user entered a bad input
            continue
        amount = float(amount)                  # Convert input to 'float' for calculation
        balance += amount                       # Add amount to balance
        print(f"Your new balance is: ${balance:,.2f}")   # Return updated balance to user
    elif user_input == "2":                     # Withdrawal function
        print("How much money would you like to withraw?")
        amount = input("Enter Amount: $")       # Get user input
        amount = amount.replace(",", "")        # Remove commas
        amount = amount.replace(" ", "")        # Remove spaces
        for i in range(len(user_input)):        # Loop through input to confirm no non-numeric characters (decimals allowed)
            if user_input[i].isnumeric() or user_input[i] == ".":
                continue
            else:
                print("ERROR:  Invalid Input!") # Return error to user and set bad_input flag
                bad_input = True
                break
        if bad_input == True:                   # Skip remaining loop if the user entered bad input
            continue
        amount = float(amount)                  # Convert input to 'float' for calculation
        if amount > balance:
            print("ERROR:  Amount not available.")  # Return error to user if the requested amount is higher than the available balance
        elif amount > max_withdraw:
            print("ERROR:  Exceeds maximum withdrawal amount.  Must be less than $10,000.00")   # Return error to user if the requested amount exceeds the maximum allowed withdrawal amount
        else:
            balance -= amount                   # Deduct amount withdrawn from the balance
            print(f"Your new balance is: ${balance:,.2f}")   # Return the updated balance to the user
    elif user_input == "3":                     # Balance check function
        print(f"Your current balance is: ${balance:,.2f}")   # Return current balance to the user