n=int(input("Enter the number till which you want to print fibonacci series: "))
a=0
b=1
print(a)
print(b)
while n-2>0:
    c=a+b
    a=b
    b=c
    n-=1
    print(c)
    
