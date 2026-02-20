secret = input()

print("\n" * 25)

attempts = 10

while attempts > 0:
    guess = input()
    
    if guess == secret:
        print("Победа!")
        break
    
    bulls = 0
    cows = 0
    
    for digit in range(4):
        if guess[digit] == secret[digit]:
            bulls += 1
        elif guess[digit] in secret:
            cows += 1
    
    print(f"Быков: {bulls} Коров: {cows}")
    attempts -= 1
else:
    print("Проигрыш!")
