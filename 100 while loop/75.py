l=[1,2,2,3,4,5,6,4,4]
out=[]

i=0
while i<len(l):
    if l[i] not in out:
        out+=[l[i]]
    i+=1
print(out)