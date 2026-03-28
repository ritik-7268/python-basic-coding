n=int(input("Enter the number: "))
temp=n
x=len(str(n))
rem=0
sum=0
while n>0:
    rem=n%10
    n=n//10
    sum=sum+rem**x
if sum==temp:
    print("armstrong number")
else:
    print("Not armstrong")
