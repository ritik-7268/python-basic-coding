s="aekoios"
i=0
while i<len(s):
    if s[i].lower() in 'aeiou':
        print(i,end=" ")
    i+=1
