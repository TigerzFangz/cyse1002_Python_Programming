# f = open("demo.txt", "r")
# data = f.read(10)
# print(dir(f))
# print(dir(__io.TextIOWrapper))
# print(data)
# line1 = f.readline()
# line2 = f.readline()
# print(line1)
# print(line2)
# lines = f.readlines()
# print(lines)
# for line in lines:
#     print(line.strip())
# print(len(lines))
# f.close()

with open("demo.txt", "+a") as f:
    # f.write("Note A\n")
    # f.write("Note B\n")
    # f.write("Note C\n")
    data = f.read()
    print(data)
# with open("demo.txt", "r") as f:
#     data = f.read()
#     print(data)

