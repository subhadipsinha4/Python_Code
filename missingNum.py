nums=[2,4,6,10,12]
r=2
for i in range(0,len(nums)-1):
    diff=nums[i+1]-nums[i]
    if diff>2:
        print("Missing number is: ",nums[i]+diff-r)