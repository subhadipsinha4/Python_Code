nums=[2,4,1,9,5,13,6]
target=7
nums2=set()
for i in range(len(nums)):
    diff=target-nums[i]
    if nums2.__contains__(diff):
        print("Pair of",target, " is: ",nums[i]," and ",diff)
        break
    nums2.add(nums[i])
