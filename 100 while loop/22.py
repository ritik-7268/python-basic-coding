# Write a program to enter the numbers till the user wants and at the end it should 
# display the sum of all the numbers entered. 
n=int(input("How many numbers you want to enter:"))
i=1
sum=0
while i<=n:
    p=int(input(f"Enter the number {i}: "))
    sum=sum+p
    i+=1
print(f"Sum of the numbers = {sum}")