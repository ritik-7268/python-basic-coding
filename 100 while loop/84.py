n=int(input("Enter the number: "))
s=n**2
sum=0
while s>0:
    sum+=s%10
    s//=10
if sum==n:
    print("Neon Number")
else:
    print("Not Neon")