text = input()
max_count = 1 
count = 1


for symbol in range(len(text)-1):
    if text[symbol] == text[symbol+1]:
        count += 1
        if count > max_count:
            max_count = count
    else:
        count = 1

print(max_count)
