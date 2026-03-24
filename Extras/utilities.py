#  Written by Matthew Badzik
#  Various code segments that I have written that may prove useful later on.


#  This code block prints the non-dunder methods for the data types included in the 'data' list.
data = [list, int, tuple, str, dict, float, bool, set]
methods = dir(data)
i = 0
while i < len(data):
    methods = dir(data[i])
    iteration = 0
    while iteration < len(methods):
        if methods[iteration][0] == "_" and methods[iteration][len(methods[iteration]) - 1] == "_":
            methods.pop(iteration)
        else:
            iteration += 1
    print(f"{data[i]}:  {methods}")
    i += 1