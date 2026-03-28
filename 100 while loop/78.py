l=[1,2,3,4,5,5.5,3+5j,'string','python']

out=[]

i=0
while i<len(l):
    if type(l[i]) in [int,float,complex,bool]:
        out+=[l[i]]
    i+=1
if len(out)>4:
    print(out[0])
else:
    print(out[-1]+10)