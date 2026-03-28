a='11001010' 
b='01110010' 

count=0

if len(a)==len(b):
    i=0
    while i<len(a):
        if not a[i]==b[i]:
            count+=1
        i+=1
else:
    print("Length of strings not same")
print(count)