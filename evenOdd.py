num=12
if num>0:
    if num%2==0:
        print("Even num")
    else:
        print("Odd num")

nums=[2,3,1,4,5,6]
result=[i for i in nums if i%2!=0]
print(result)