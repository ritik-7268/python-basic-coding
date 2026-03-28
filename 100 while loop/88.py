s=input("Enter the string: ")
i=0
count=0
while i<len(s):
    if  s[i] not in 'aeiou' and s[i].isalpha():
        count+=1
    i+=1
print(count)