word="Jalpaiguri"
vowel=0
consu=0
for i in word:
    if i.isalpha():
        if i == 'a'or i=='e' or i=='i' or i=='o' or i=='u':
            vowel+=1
        else:
            consu+=1
print(vowel," ",consu)