nums=[23,45,1,78,40,3]

for i in range(0,len(nums)):
    for j in range(0,len(nums)-1):
        if nums[j]>nums[j+1]:
            temp=nums[j]
            nums[j]=nums[j+1]
            nums[j+1]=temp

print(nums)

if nums==sorted(nums):
    print("True")
else:
    print("False")
