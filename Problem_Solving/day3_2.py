numbers = [4, 5, 1, 2, 1, 4, 5, 6, 7, 2]

frequency = {}

# Step 1: Count frequency
for n in numbers:
    if n in frequency:
        frequency[n] += 1
    else:
        frequency[n] = 1

# Step 2: Find first non-repeating number
for n in numbers:
    if frequency[n] == 1:
        print("First non-repeating number:", n)
        break
else:
    print("No single element found")