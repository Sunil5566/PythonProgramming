"""
Day 16 – Two Sum II (Two Pointers)

Given a sorted list of integers and a target value, find two numbers whose sum equals the target.

Return the 1-based indices of those two numbers.

Example:
numbers = [2, 7, 11, 15]
target = 9

Expected Output: [1, 2]

Explanation:
2 + 7 = 9, which matches the target.
Therefore, return the indices of these two numbers as [1, 2].
"""

def sum_of_num(numbers, target):
    left_pointer = 0
    right_pointer = len(numbers) -1
    



    for i in range(len(numbers)):
        for j in range(i+1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                return [i+1, j+1]
            elif numbers[i] + numbers[j] < target:
                right_pointer -= 1
            elif numbers[i] + numbers[j] > target:
                left_pointer += 1
            else:
                return "Target not found"
print(sum_of_num([2,7,11,15], 9))            

            


