sentence = input()

word = sentence.split()
word.sort(key=len)

print(" ".join(word))
