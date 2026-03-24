#  Written by Matthew Badzik
#  This is a project to be submitted for a mid-term project.
#  This program is a basic linear calculator without error handling. Should the user input an unsupported symbol or an incorrectly formatted formula it will break.

print("Please enter a formula to be calculated.\nCurrently supports formulas of any length using any linear combination of addition, subtraction, multiplication, and division.\nGrouping symbols, exponents, logarithms, and percentages are not yet supported.\nType 'exit' to exit or 'debug' to enable or disable mathematical process display.")

#  Variable declaration
iteration = 0
storage = ""
terminate = False
alpha = False
formula = []
multiply = False
divide = False
operator = ""
op_pos_multi = 0
op_pos_div = 0
debug = False

#  Primary program loop
while not terminate:
    iteration = 0       # Variable resets
    formula.clear()
    alpha = False
    user_input = input("\nYour formula: ")      # Get user input
    user_input = user_input.replace(" ", "")    # Remove all spaces
    if user_input.lower() == "exit":            # Checks for manual termination command from user
        print("Thank you. Goodbye.")
        terminate = True
        break
    if user_input.lower() == "debug" and debug == False:        # Checks for debug command from user and enables if not running
        print("Debug: Show Work Enabled")
        debug = True
        continue
    elif user_input.lower() == "debug" and debug == True:       # Checks for debug command from user and disables if running
        print("Debug: Show Work Disabled")
        debug = False
        continue
    #  Loop checks for alphabet characters and resets primary loop if found.
    #  Loop converts user input string into a formula formatted list
    while iteration < len(user_input):
        if user_input[iteration].isalpha() == True:
            print("Letters are not supported.  Please try again.")          # Return error to user regarding the use of alphabet characters
            alpha = True
            break
        if user_input[iteration].isnumeric() or user_input[iteration] == ".":       # Packages number and decimal points into float values before loading them into the list
            storage += user_input[iteration]
        else:
            formula.append(float(storage))          # Stores the packaged float value
            storage = ""                            # Clears storage for next float
            formula.append(user_input[iteration])   # Stores the operator in the list
        if iteration == len(user_input) - 1:        # Stores the final packaged float value in the list at the end of user input
            formula.append(float(storage))
            storage = ""
        iteration += 1
    #  Calculation loop performs mathematical operations on the formula list
    while len(formula) > 1:
        multiply = False
        divide = False
        if "*" in formula:                                  # Checks for multiplication operator in the formula and logs position
            multiply = True
            op_pos_multi = formula.index("*")
        if "/" in formula:                                  # Checks for division operator in the formula and logs position
            divide = True
            op_pos_div = formula.index("/")
        if debug == True:
            print(formula)
        if multiply == True or divide == True:              # Determines order of operations and operates from left to right
            if op_pos_multi != 0 and op_pos_div != 0:
                if op_pos_multi < op_pos_div:
                    operator = op_pos_multi
                else:
                    operator = op_pos_div
            elif op_pos_multi != 0:
                operator = op_pos_multi
            else:
                operator = op_pos_div
            if formula[operator] == "*":                    # Performs multiplication or division
                formula[operator] = formula[operator - 1] * formula[operator + 1]
            else:
                formula[operator] = formula[operator - 1] / formula[operator + 1]
            if debug == True:
                print(formula)
            formula.pop(operator + 1)           # Removes processed value from list
            formula.pop(operator - 1)           # Removes processed value from list
            op_pos_multi = False                # Resets muliplication operator position
            op_pos_div = False                  # Resets division operator position
            continue
        if formula[1] == "+":                               # Performs addition or subtraction
            formula[1] = formula[0] + formula[2]
        elif formula[1] == "-":
            formula[1] = formula[0] - formula[2]
        if debug == True:
            print(formula)
        formula.pop(2)                          # Removes processed value from list
        formula.pop(0)                          # Removes processed value from list
        if debug == True:
            print(formula)
    if terminate == False and alpha == False:                       # Print the result of user inputted formula
        print(f"The output of your formula is: {formula[0]:n}")