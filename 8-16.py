text = input()
count = 0
correct = True

for symbol in text:
    if symbol == '(':
        count += 1
    elif symbol == ')':
        count -= 1
    
    if count < 0:
        correct = False
        break

if count != 0:
    correct = False

if correct:
    print("Скобки расставлены правильно")
else:
    print("Скобки расставлены неправильно")
