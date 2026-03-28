num=int(input("Enter a number :"))
i=2
flag=False
while i<num:
    if num%i==0:
        i+=1
        break
    else:
        flag=True
if flag==True:
    print("Prime")
else:
    print("Not Prime")
