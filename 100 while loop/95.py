l=[0,1,2.2,True]
out=[]
i=0
while i<len(l):
    if type(l[i])==int:
        out+=[l[i]]
    i+=1
print(out)
