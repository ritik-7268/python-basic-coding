input=['jiocinema.com','file.py','web.html']
output=[]
i=0
while i<len(input):
    l=input[i].split(".")
    output.append(l[-1])
    i+=1
print(output)