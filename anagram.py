str1="listen"
str2="silent"

str1=str1.upper()
str2=str2.upper()

if sorted(str1)==sorted(str2):
    print("Anamgram")
else:
    print("not anagram")