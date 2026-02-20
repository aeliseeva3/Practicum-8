sentence = input()
words = sentence.split()

first = words[0]

for word in words[1:]:
    if word != first and len(word) == len(set(word)):
        print(word)
