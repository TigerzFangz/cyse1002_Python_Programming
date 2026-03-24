# donuts = 1
# y = input("What multiplication table would you like? (Numbers only please.)")
# while donuts <= 10:
#     print(f"{y} x {donuts} = {y * donuts}") 
#     donuts += 1

attempts = 1
pin = input("Please enter your pin: ")
while pin != "1234" and attempts < 3:
    pin = input(f"You have entered the wrong pin. Attempts remaining: {3 - attempts}\nPlease enter your pin:")
    attempts += 1
if pin == "1234":
    print("Access Granted")
else:
    print("You have entered the wrong pin too many times.\nAccess Denied.")