s= input("Enter a string: ")

l = s.split()

longest_length = 0
i=0
while i<len(l):
    if len(l[i])>longest_length:
        longest_length=len(l[i])
    i+=1


print(f"The length of the longest word is: {longest_length}")
