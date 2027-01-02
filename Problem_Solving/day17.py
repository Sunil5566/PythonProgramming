#🐍 LeetCode Challenge: 1281. Subtract the Product and Sum of Digits of an Integer

"""
Formula:

Answer = Product of digits - Sum of digits


Input: n = 234
Output: 15

Explanation:
Product = 2 * 3 * 4 = 24
Sum = 2 + 3 + 4 = 9

Answer = 24 - 9 = 15
"""

class Solution():
    def SubtractProductAndSum(self, n:int) -> int:
        product = 1
        sum = 0
        for char in str(n):
            digit = int(char) #convert character back to int
            product *= digit
            sum += digit
            
        return product - sum
            

sol = Solution()
result = sol.SubtractProductAndSum(1234)
print(result)