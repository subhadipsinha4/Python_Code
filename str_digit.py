def checkString(word):
    for i in word:
        if i.isalpha():
            return False
    return True

print("Is string only digit: ",checkString("12345A"))