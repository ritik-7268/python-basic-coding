
digit_names = {
    '0': 'Zero',
    '1': 'One',
    '2': 'Two',
    '3': 'Three',
    '4': 'Four',
    '5': 'Five',
    '6': 'Six',
    '7': 'Seven',
    '8': 'Eight',
    '9': 'Nine'
}
n= input("Enter a number: ")
out = ""
for i in n:
    out += digit_names[i] + " "
print(out)
