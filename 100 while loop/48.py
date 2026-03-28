l=[121,'Nitin','python']
out=[]
i=0
while i<len(l):
    if type(l[i])==str and l[i].lower()==l[i][::-1].lower():
        out+=[l[i]]
    i+=1
print(out)
