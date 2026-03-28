input='hai hello good morning'
l=input.split()
output={}
i=0
while i<len(l):
    if len(l[i])%2==1:
        output[l[i]]=l[i][len(l[i])//2]
    else:
        output[l[i]]=l[i][0]+l[i][-1]
    i+=1
print(output)