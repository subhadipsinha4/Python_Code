word="aaabbcc"
dict={}
compress=""
for i in word:
    dict[i]=dict.get(i,0)+1
for key,value in dict.items():
    compress=compress+key+str(value)
print(compress)