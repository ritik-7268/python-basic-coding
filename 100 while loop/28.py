# . Write a python program  to sum the sequence: 
# 1 + 1/1! + 1/2! + 1/3! + …….. + 1/n! 
def fact(n):
    i=1
    fact=1
    while i<=n:
        fact=fact*i
        i+=1
    return fact
    

n=int(input("Enter the last number : "))
i=1
sum=1
while i<=n:
    sum=sum+(1/fact(i))
    i+=1
print(sum)