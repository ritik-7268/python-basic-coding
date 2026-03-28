input=['jiocinema.com' , 'file.py' , 'web.html' , 'amazon.com' , 'text.py']
output={}
i=0
while i<len(input):
    l=input[i].split(".")
    output[l[-1]]=[l[0]]
    i+=1
print(output)