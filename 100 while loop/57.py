input=['hai',89,3.4,'hello',90,'py']
output={}
i=0
while i<len(input):
    if type(input[i])==str:
        output[input[i]]=input[i][0]+input[i][-1]
    i+=1
print(output)



