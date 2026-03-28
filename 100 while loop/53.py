s="Python Is Very Easy Language"
out=""
i=0
while i<len(s):
    if "a"<=s[i]<="z":
        out+=chr(ord(s[i])-32)
    elif "A"<=s[i]<="Z":
        out+=chr(ord(s[i])+32)
    else:
        out+=s[i]
    i+=1
print(out)
