nums=[1,2,0,0,3,0,4]
pos=0

for i in range(0,len(nums)):
    if nums[i]!=0:
        nums[pos],nums[i]=nums[i],nums[pos]
        pos+=1
print(nums)