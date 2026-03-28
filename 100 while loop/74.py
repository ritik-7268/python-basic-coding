s="pankaj"
d={}

count=0

i=0
while i<len(s):
    if s[i] in d:
        d[s[i]]+=1
    else:
        d[s[i]]=1 
    i+=1
print(d)