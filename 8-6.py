sentence = input()

word = sentence.split()
return_word = word[::-1]
result = " ".join(return_word)

print(result)
