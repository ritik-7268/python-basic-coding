t=(1,2,1)
o=()
i=len(t)-1
while i>=0:
    o+=(t[i],)
    i-=1
if o==t:
    print('palindrome')
else:
    print('Not a palindrome')