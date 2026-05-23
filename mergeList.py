list1=[1,2,3]
list2=['a','b','c']
list3=[]
print("concatinte two list")
print(list1+list2)

result=list(zip(list1,list2))
print("Pair two list: ")
print(result)

for i in range(0,len(list1)):
    list3.append(list1[i])
    list3.append(list2[i])
print(list3)

