cities = input().split()
winner = "Петя"

for digit in range(len(cities) - 1):
    last = cities[digit][-1].lower()
    first = cities[digit + 1][0].lower()
    
    if last != first:
        if (digit - 1) % 2 == 0:
            winner = "Петя"
        else:
            winner = "Вася"
        break
else:
    winner = "Петя" if (len(cities) - 1) % 2 == 0 else "Вася"
print(winner)
