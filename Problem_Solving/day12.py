numbers = [1, 7, 3, 6, 5, 6]

total_sum = sum(numbers)
left_sum = 0

for i in range(len(numbers)):

    current_element = numbers[i]

    right_sum = total_sum - left_sum - current_element

    if left_sum == right_sum:
        print("Pivot Index:", i)
        break

    left_sum = left_sum + current_element

else:
    print("No index found: -1")

    