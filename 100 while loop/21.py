# #Write a program to add first n terms of the following series using a while loop: 
# 1/1! + 1/2! + 1/3! + …….. + 1/n! 
import math

n=int(input("Enter the last number: "))
i=1
sum=0
fact=1

while i<n:
    sum=sum+(1/math.factorial(i))
    i+=1
print(sum)