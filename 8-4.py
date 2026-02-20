text = input()
counts = {}


for symbol in text:
    if symbol in counts:
        counts[symbol] += 1
    else:
        counts[symbol] = 1


for symbol in counts:
    if counts[symbol] == 3:
        print(symbol)
        break
