# fruit = ['Apple', 'Banana', 'Cherry', 'Mango', 'Kiwi']
# print(fruit.count('Apple'))
# print(fruit[0])
# print(fruit[1])
# print(fruit[2])
# print(fruit[-1])
# print(fruit)
# fruit.append("Orange")
# print(fruit)
# fruit.insert(2, "Pomegranite")
# print(fruit)
# fruit.remove("Banana")
# print(fruit)
# fruit.pop()
# print(fruit)
# fruit.pop(2)
# print(fruit)

# iteration = len(fruit) - 1
# while iteration <= 0:
#     print(fruit[iteration])

# print(dir(list))

# languages = ["Rust", "C++", "Java", "Python", "Javascript"]
# print(f"Length: {len(languages)}")
# languages.reverse()
# print(f"Reversed: {languages}")
# languages.sort()
# print(f"Sorted: {languages}")
# languages.sort(reverse=True)
# print(f"Sorted in reverse: {languages}")
# languages.sort(key=len)
# print(f"Sorted by length: {languages}")
# copy_list = languages.copy()
# print(f"Copied list: {copy_list}")

# print(dir(tuple))
# methods = dir(list)
# start = methods.index("append")
# print(methods[start:])
# print(dir(int))

# fruit = ['Apple', 'Banana', 'Cherry', 'Mango', 'Kiwi']
# for i in fruit:
#     print(i)

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# for i in numbers:
#     if i % 2 == 0:
#         continue
#     else:
#         print(i)

# servers = ["app01", "dba01", "cache01"]
# logs = ["error.log", "sys.log", "app.log"]
# for s in servers:
#     print("Checking: ", s)
# for l in logs:
#     print("Reading:", l)


# for i in range(5):
#     print(i)
# print("\n")
# for j in range(1, 10, -1):
#     print(j)


# servers = ["Server1", "Server2"]
# services = ["Nginx", "MySQL"]
# for server in servers:
#     for service in services:
#         print(f"Checking {service} on {server}...")


# user_input = input("Enter a number to see a multiplication table: ")
# for i in range(1, 11, 1):
#     print(f"{user_input} x {i} = {int(user_input) * i}")

# user_input = input("What is your name? ")
# user_input = "Matthew"
# print(len(user_input))
# for i in user_input:
#     print(i)


# for i in range(1, 101):
#     if i % 2 == 0:
#         print(i)

# try:
#     num_1 = 10
#     num_2 = 2

#     result = num_1/num_2
#     print(result)

# except ZeroDivisionError:
#     print("Not Allowed")

# except TypeError:
#     print("Not Allowed")

# finally:
#     print("This will ALWAYS run.  End of program.")

# try:
#     x = int("100")

# except:
#     print("Error")

# else:
#     print("Success!  No error.")

# try:
#     with open("demo.txt", "r") as f:
#         pass
# except:
#     print("File missing.")
# else:
#     print("This is the ELSE part.")
# finally:
#     print("Cleaning up...")

# while True:
#     try:
#         a = int(input("Enter a numerator: "))
#         b = int(input("Enter a denominator: "))
    
#         result = a / b

#     except ZeroDivisionError:
#         print("Error: You cannot divide by zero!")

#     except ValueError:
#         print("Please enter numbers only.")

#     except KeyboardInterrupt:
#         print("== Program Terminated ==")
#         break

#     else:
#         print(f"Division successful! Result = {result}")

#     finally:
#         print("Program completed.")

fruit = ["Apple", "Banana", "Mango"]
try:
    print(fruit[3])
except IndexError:
    print("Index not in list.")