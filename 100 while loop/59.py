# s=input("Enter the string: ")
# i=0
# count=0
# while i<len(s):
#     if s[i].lower() in 'aeiou':
#         count+=1
#     i+=1
# print(count)


s=(input("enter a string :"))
count=0
for i in s:
    if i.lower()in'aeiou':
        count+=1
print("vowel count",count)

# s = input("Enter a string: ")
# count = 0

# for i in s:  # Iterate over each character in the string
#     if i.lower() in 'aeiou':  # Check if it's a vowel (case insensitive)
#         count += 1

# print("Vowel count:", count)