# n=153
# temp=n
# sum=0
# l=len(str(temp))
# while n>0:
#     rem=n%10
#     sum+=rem**l
#     n//=10
# if sum==temp:
#     print('amg')
# else:
#     print('not')

# n=121
# temp=n
# sum=0
# while n>0:
#     rem=n%10
#     sum=sum*10+(rem)
#     n//=10
# if sum==temp:
#     print("pali")
# else:
#     ("not pali")


# def strong(n):
#     temp=n
#     sum=0
#     fact=1
#     while n<0:
#         rem=n%10
#         sum+=fact*rem
#         n//=10
#     if sum==temp:
#         return 'true'
#     else:
#         return 'false'
# print(strong(145))

# n=int(input("enter a number :"))
# count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
    
# if count==2:
#     print("prime")
# else:
#     print("not prime")

# def fact(n):
#     if n==0 or n==1:
#         return 1
#     return n * fact(n-1)
# print(fact(5))
n=3
a=0
b=1
i=0
while i<n:
    print(a)
    sum=a+b
    b=a
    a=sum
i+=1