class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        for i in range(n, (n * n) + 2, n):
            if i % 2 == 0:
                return i