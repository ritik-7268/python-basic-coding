input='hai hello'
l=input.split()
output={}
i=0
while i<len(l):
    j=0
    count=0
    while j<len(l[i]):
        if l[i][j] in 'aeiou':
            count+=1
        j+=1
    output[l[i]]=count
    i+=1
print(output)

