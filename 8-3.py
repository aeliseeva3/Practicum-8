text = input()
letters = []


for symbol in text:
    if 'а' <= symbol <= 'я' or 'А' <= symbol <= 'Я' or 'a' <= symbol <= 'z' or 'A' <= symbol <= 'Z':
        lower_symbol = symbol.lower()
        if lower_symbol not in letters:
            letters.append(lower_symbol)

print(len(letters))
