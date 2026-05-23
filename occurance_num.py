data={}
nums=[1,2,3,3,2,6,1,9,8,1,4]

for i in range(0,len(nums)):
    data[nums[i]]=data.get(nums[i],0)+1
print(data)

for key,values in data.items():
    if values>1:
        print("key: ",key, " value: ",values)

print("non repetative")
for key,value in data.items():
    if value==1:
        print("Key: ",key,value)