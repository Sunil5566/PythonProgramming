numbers = [0, 1, 0, 3, 12]

i = 0

while i < len(numbers):
    print("i:", i, "numbers:", numbers)

    if numbers[i] == 0:
        zero = numbers.pop(i)
        numbers.append(zero)
    else:
        i += 1

    if i > 10:
        print("Stopping loop")
        break