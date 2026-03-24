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


# def greet(name):
#     print(f"Hello, {name.title()}!")

# greet("Mathew Badzik")

# def check_even_odd(number):
#     """Check whether a number is even or odd."""
#     if number % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"
    
# print(check_even_odd(int(input("Please enter a number: "))))

# def area(length, width):
#     area = length * width
#     return area

# print(f"Area 1: ", area(5, 3))
# print(f"Area 2: ", area(10, 4))
# print(f"Area 3: {area(7, 8)}")

# def larger_number(num1, num2):
#     if num1 > num2:
#         return num1
#     else:
#         return num2
    
# x = 4
# y = 2

# print(f"The larger number is: {larger_number(x,y)}")

# def larger_number(num1, num2):
#     if num1 > num2:
#         return num1
#     else:
#         return num2
    
# user_input = input("Please enter 2 numbers separated by a comma: ")
# user_input.replace(" ", "")

# storage = ""
# x = 0
# y = 0

# for i in user_input:
#     if i.isnumeric():
#         storage += i
#     else:
#         x = int(storage)
#         storage = ""
# y = int(storage)

# print(f"The larger number is: {larger_number(x,y)}")


# def count_vowels(text):
#     """Return the number of vowels in a given string."""
#     vowels = "aeiou"          # all lowercase vowels
#     text = text.lower()       # convert the entire string to lowercase
#     count = 0                 # counter to store number of vowels
#     for ch in text:
#         if ch in vowels:      # check each letter against vowels
#             count += 1
#     return count
 
# # Example usage
# sentence = input("Enter a sentence: ")
# print("Number of vowels:", count_vowels(sentence))

def count_vowels(text):
    vowels = "aeiou"
    text = text.replace(" ", "")
    text = text.lower()
    text = list(text)
    s

    return text

x = "Matthew Badzik"

print(count_vowels(x))