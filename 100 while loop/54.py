s="Python Is Very Easy Language"
i=0
out=""
while i<len(s):
    if "a"<=s[i]<="z" and ord(s[i])%2==0:
        out+=s[i]
    i+=1
print(out)
