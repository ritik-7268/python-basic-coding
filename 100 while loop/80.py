
input_list = [1, 2, 3, 4, 5, 6]
value = int(input("Enter the value for sublist length: "))


output = []


i = 0
while i < len(input_list):
    sublist = input_list[i:i + value]
    output.append(sublist)
    i += value

print(output)
