hint = input()
word = input()

print("\n" * 25)

guessed = ['*'] * len(word)
attempts = 10


while attempts > 0:
    print(hint)
    print(''.join(guessed))
    choice = input("Буква или слово (0 - буква, 1 - слово)?")
    
    if choice == '0':  
        letter = input()
        found = False
        for letters in range(len(word)):
            if word[letters].lower() == letter.lower() and guessed[letters] == '*':
                guessed[letters] = word[letters]  
                found = True
        
        if not found:
            attempts -= 1  
        
    elif choice == '1':  
        answer = input()
        if answer.lower() == word.lower():
            print("Победа!")
            break
        else:
            attempts -= 1  

    if '*' not in guessed:
        print(word)
        print("Победа!")
        break
else:
    print("Проигрыш!")
