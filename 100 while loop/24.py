# Write a program to find the HCF of two numbers entered from the user.
a=int(input("Enter the first number: "))
b=int(input("Enter the first number: "))

if a>b:
    smaller=b
else:
    smaller=a

hcf=1
i=1

while i<=smaller:
    if (a%i==0) and (b%i==0):
        hcf=i
    i+=1
print(hcf)