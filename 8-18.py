text = input()
width = int(input())

words = text.split()

lines = []
current_line = []
current_len = 0

for word in words:

    if current_len + len(word) + len(current_line) <= width:
        current_line.append(word)
        current_len += len(word)
    else:

        
  
