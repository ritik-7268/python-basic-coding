l = [1234, 2468, 13579, 8241, 5678, 123, 2345, 9801]

out = []

i=0
while i<len(l):
    num_str = str(l[i])
    if (len(num_str) > 3 and int(num_str[0])%2==0 and int(num_str[-1])%2== 1):                # Ends with an odd digit
        out.append(l[i])
    i+=1


print(out)
