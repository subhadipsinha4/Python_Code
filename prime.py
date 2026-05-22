num=10
i=0
count=2
if num>1:
    for i in range(2,num):
        if (num%i==0):
            print("Not prime number: ",num)
            count+=1
            break
    if count==2:
        print("Prime number: ",num)