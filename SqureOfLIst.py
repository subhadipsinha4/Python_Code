nums=[2,4,6,7,8]

result=[i*i for i in nums]
print(nums)


result1=lambda x: x*x

for i in nums:
    print(result1(i))

result2=list(map(lambda x: x*x,nums))
print(result2)

