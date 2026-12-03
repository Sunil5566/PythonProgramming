numbers = [4, 5, 1, 2, 1, 4, 5, 6, 7, 2]

frequency = {}


for n in numbers:
    if n in frequency:
        frequency[n] += 1
    else:
        frequency[n] = 1


for n in numbers:
    if frequency[n] == 1:
        print("First non-repeating number:", n)
        break
else:
    print("No single element found")