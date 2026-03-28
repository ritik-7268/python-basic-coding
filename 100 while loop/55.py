input='abcd'
output={}
i=0
while i<len(input):
    output[input[i]]=ord(input[i])
    i+=1
print(output)