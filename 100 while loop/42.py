# n=int(input('Enter the number: '))
# i=1
# while i<=n:
#     if n%i==0:
#         print(i,end=" ")
#     i+=1

def num_pal(n):
    temp=n
    rev=0
    while n>0:
        rev=rev*10+(n)