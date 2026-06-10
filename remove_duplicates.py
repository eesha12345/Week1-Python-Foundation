numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6]

unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print("Original list:", numbers)
print("Without duplicates:", unique_numbers)