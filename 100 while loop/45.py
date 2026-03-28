x=eval(input('Enter the list: '))
i=0
out_pos=[]
out_neg=[]
while i<len(x):
    if x[i]>0:
        out_pos+=[x[i]]
    elif x[i]<0:
        out_neg+=[x[i]]
    i+=1
print(f"Positive integers are : {out_pos}")
print(f"Negative integers are : {out_neg}")
