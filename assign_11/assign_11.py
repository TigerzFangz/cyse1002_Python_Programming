# Written by Matthew Badzik on 2025/11/20
# This is a short program for analyzing log in attempt logs.

log = ""
failures = 0
failed_accounts = []

with open("assign_11/login_attempts.txt", "r") as file:
    log = file.readlines()

print("Printing log file...\n")
for i in log:
    i = i.strip()
    if i[0] == "F":
        failures += 1
        storage = i.split(" ")
        failed_accounts.append(storage[1])
    print(i)

print("\n========================\n|   Security Summary   |\n========================")
print(f"There were {failures} failed login attempts.")
print(f"The following accounts failed to login:\n{failed_accounts}")