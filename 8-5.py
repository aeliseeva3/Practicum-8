line_1 = input()
line_2 = input()
line_3 = input()


for symbol in line_1 + line_2 + line_3:
    if (symbol in line_1) + (symbol in line_2)\
     + (symbol in line_3) == 1:
        print(symbol, end="")
