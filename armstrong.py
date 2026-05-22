num=153
num1=153
sum=0
temp=0
if num>0:
    while(num>0):
        temp=num%10
        sum=sum+temp**3
        num=num//10
if sum==num1:
    print("Armstrong number")
else:
    print("Not Armstrong")

