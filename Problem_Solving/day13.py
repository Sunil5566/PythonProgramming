#Second Largest Number
numbers = [10, 5, 20, 8, 20, 15]

largest = float('-inf')
second_largest = float('-inf')

for n in numbers:
    if n>largest:
        second_largest = largest
        largest = n
    elif n > second_largest and n != largest:
        second_largest = n
print(second_largest)            




