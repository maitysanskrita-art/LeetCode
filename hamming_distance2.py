
class Solution:
    def totalHammingDistance(self, nums: list[int]) -> int:

        total = 0
        n = len(nums)

        for i in range(32):

            ones = 0

            for num in nums:
                if (num >> i) & 1:
                    ones += 1

            zeros = n - ones

            total += ones * zeros

        return total
