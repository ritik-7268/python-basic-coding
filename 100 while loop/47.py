# Q47. Write a program to fetch only even values from a dictionary. 
dic = {'val1':10, 'val2':20, 'val3':23, 'val4':22 }
out={}
i=0
if dic.keys()%2==0:
    out[dic.values]=dic.keys()
print(out)