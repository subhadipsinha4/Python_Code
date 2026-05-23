data={}
text="Subhaddipp Siinhaaa"

for i in range(0,len(text)):
    data[text[i]]=data.get(text[i],0)+1

print("repetative")
for key,value in data.items():
    if value>1:
        print("Key: ",key,value)
max_value=0
max_key=""
print("max repetative char")
for key,value in data.items():
    if value>max_value:
        max_value=value
        max_key=key
print("Max Key: ",max_key, " value: ",max_value)
print("non repetative")
for key,value in data.items():
    if value==1:
        print("Key: ",key,value)
