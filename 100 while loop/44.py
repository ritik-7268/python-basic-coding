s=input("Enter the string: ")
out=""
i=0
while i<len(s):
    if "A"<=s[i]<="Z":
        out+=s[i]
    i+=1
print(out)