s="!@#spydy&*"
out=""
i=0
while i<len(s):
    if not s[i].isalnum():
        out+=s[i]
    i+=1
print(out)