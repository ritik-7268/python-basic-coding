inp='hai hello how are you'
out=""
i=0
while i<len(inp):
    if inp[i]==" ":
        out+="**"
    else:
        out+=inp[i]
    i+=1
print(out)