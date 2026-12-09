#Removing duplicate elements from list
numbers = [1, 1, 2, 2, 3, 4, 4, 5]

for i in range(len(numbers)):
    for j in range(i +1, len(numbers)):
        if numbers[i] == numbers[j]:
            numbers.pop(numbers[j])
print(numbers)            
            