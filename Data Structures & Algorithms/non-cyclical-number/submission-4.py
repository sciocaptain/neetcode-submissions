import math

class Solution:
    def isHappy(self, n: int) -> bool:
        visited = set()
        while n not in visited:
            visited.add(n)
            str_digit = str(n)
            summation = 0
            for char_digit in str_digit:
                summation += int(char_digit) ** 2
            n = summation
        
        return True if n == 1 else False
        
