numbers=[]
i=0
while i<10:
    n=int(input("Enter the numbers: "))
    numbers.append(n)
    i+=1
largest=max(numbers)
smallest=min(numbers)

print("Largest:",largest)
print("Smallest:",smallest)