# # Input from user
num = int(input("Enter a number: "))

# Calculate the square of the number
square = num ** 2

# Initialize variables
temp_num = num
is_automorphic = True

# Check if the last digits match
while temp_num > 0:
    if square % 10 != temp_num % 10:
        is_automorphic = False
        break
    # Remove the last digit from both numbers
    square //= 10
    temp_num //= 10

# Output the result
if is_automorphic:
    print(f"{num} is an automorphic number.")
else:
    print(f"{num} is not an automorphic number.")
