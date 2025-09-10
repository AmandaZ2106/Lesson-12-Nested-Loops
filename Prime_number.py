urange=int(input("Please enter the max number in the range:"))
lrange=int(input("Please enter the min number in the range:"))
for num in range(lrange,urange+1):
    if num>1:
        for i in range(2,num):
            if num%i==0:
                break
        else:
            print("The prime number(s) are:",num)  
