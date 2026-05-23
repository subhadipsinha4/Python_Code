word="madam"
new_word=""

for ch in word:
    if ch not in new_word:
        new_word =new_word+ch
print(new_word)