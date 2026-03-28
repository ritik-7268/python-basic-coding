s=input("Enter the string: ")
upper=""
lower=""
num=""
spl=""
i=0
while i<len(s):
    if "A"<=s[i]<="Z":
        upper+=s[i]
    elif "a"<=s[i]<="z":
        lower+=s[i]
    elif "0"<=s[i]<="9":
        num+=s[i]
    else:
        spl+=s[i]
    i+=1
print(f"Uppercase characters : {upper}")
print(f"Lowercase characters : {lower}")
print(f"Numerical characters : {num}")
print(f"Special characters : {spl}")
