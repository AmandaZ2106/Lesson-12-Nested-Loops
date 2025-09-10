num=float(input("Please enter a decimal number:"))
temp=num
binary=""
if num<0:
    print("Enter a number that is greater than 0")
else:    
    while temp>0:
       integer=int(temp)
       remainder=integer%2
       binary=str(remainder)+binary
       temp=temp//2
print("The binary of",num,"is",binary)    

        
