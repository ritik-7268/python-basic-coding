a=int(input("Enter the lower limit: "))
b=int(input("Enter the upper limit: "))
i=a
sum_odd=0
sum_even=0
while i<=b:
    if i%2==0:
        sum_even+=i
    elif i%2==1:
        sum_odd+=i
    i+=1

print("Sum of odd numbers present in the range: ",sum_odd)
print("Sum of even numbers present in the range: ",sum_even)
