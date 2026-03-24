response = False

while not response:
    user_input = input("Did you take some time to practice Python today?")
    if user_input == "YES" or user_input == "YEs" or user_input == "Yes" or user_input == "yes" or user_input == "yeS" or user_input == "yES":
        response = True
        print("Good Job!")
    elif user_input == "NO" or user_input == "No" or user_input == "no" or user_input == "nO":
        response = True
        print("Well then you should be studying!")
    else:
        print("I'm sorry, my responses are limited.  You must answer yes or no.")
