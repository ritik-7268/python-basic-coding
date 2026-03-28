n=int(input("Enter a number to check for palindrome: "))
temp=n
rev=0
while n>0:
    rev=rev*10+n%10
    n//=10
if temp==rev:
    print(f" {temp} is palindrome")
else:
    print(f" {temp} is not palindrome")
