text = input()
max_count = 0
count = 0


for space in text:
    if space == ' ':  
        count += 1
        if count > max_count:
            max_count = count
    else:
        count = 0

print(max_count)
