#  Write a program to enter the numbers till the user enter ZERO and at the end it should 
# display the count of positive and negative numbers entered. 
pos_count=0
neg_count=0
n=int(input("Enter the numbers: "))
while n!=0:
    # if n==0:
    #     break
    if n>0:
        pos_count+=1
    elif n<0:
        neg_count+=1
    n=int(input("Enter the numbers: "))

print(f"Positive numbers = {pos_count}")
print(f"Negative Numbers = {neg_count}")