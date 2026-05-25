nums=[2,3,4,5,6,7,8]

result=[i*i for i in nums]

print(result)
result1=list(map(lambda x: x*x,nums))
print(result1)