# Write a program to convert Decimal to Binary.
n=int(input("Enter the decimal number  :"))
bin=""
if n==0:
    bin="0"
else:
    while n>0:
        rem=n%2
        bin=str(rem)+bin
        n=n//2
print(bin)