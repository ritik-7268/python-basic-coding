num=int(input("Enter the number :"))
temp=num
sum=0
prod=1

while temp>0:
    rem=temp%10
    sum=sum+rem
    prod=prod*rem
    temp=temp//10
if sum==prod:
    print("spy number")
else:
    print("Not")