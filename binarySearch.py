nums=[10,2,4,5,9,3,12]
nums.sort()
item=10
low=0
high=nums.__len__()
while(low<=high):
    mid=(low+high)//2
    if nums[mid]==item:
        print("available location: ",mid)
        break
    elif nums[mid]> item:
        high=mid-1
    else: 
        low=mid+1
    