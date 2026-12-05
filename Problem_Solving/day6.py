# Most repeating frequency number to print
# numbers = [2, 5, 3, 2, 8, 2, 5, 3, 5, 5] from this list 5

numbers = [2, 5, 3, 2, 8, 2, 5, 3, 5, 5]
frequency = {}
for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
    
highest_frequency = 0
most_repeated = None
for key,value in frequency.items():
    if value  > highest_frequency:
        highest_frequency = value
        most_repeated = key
print("Frequency:", frequency)
print("Most repeated number:", most_repeated)
print("Highest frequency:", highest_frequency)