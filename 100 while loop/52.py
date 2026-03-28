s="PYthon is very easy language"
out=""
i=0
while i<len(s):
    if "a"<=s[i]<="z":
        out+=chr(ord(s[i])-32)
    else:
        out+=s[i]
    i+=1
print(out)
