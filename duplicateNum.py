nums=[1,2,3,2,1]
data={}

for i in range(0,len(nums)):
    data[nums[i]]=data.get(nums[i],0)+1
for key,value in data.items():
    if value>1:
        print("Dup",key," value:",value)