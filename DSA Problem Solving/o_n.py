#As there input increase the time complexity also increase.. for example
#To find largest number from any list.. if numbers in list increases time complexity also increase.

#.....................#
# numbers = [12, 45, 7, 89, 23, 56, 34]

# lar_num = 0

# for n in numbers:
#     if n > lar_num:
#         lar_num = n

# print("Largest number", lar_num)


def find_largest(numbers):
    lar_num = numbers[0]

    for n in numbers:
        if n > lar_num:
            lar_num = n
    return lar_num

numbers = [12, 45, 7, 89, 23, 56, 34]
result = find_largest(numbers)

print("Largest number:", result)



