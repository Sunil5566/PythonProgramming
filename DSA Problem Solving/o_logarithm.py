def find_name(names, target):
    left = 0
    right = len(names) - 1

    while left <= right:
        middle = (left + right) // 2

        if names[middle] == target:
            return middle

        elif names[middle] < target:
            left = middle + 1

        else:
            right = middle - 1

    return -1


names = ["Kamala", "Prince", "Rashmi", "Samjhana", "Subin", "Sunil", "Surya"]

target = "Surya"

result = find_name(names, target)

if result != -1:
    print("Found at index:", result)
else:
    print("Name not found")