
class Solution:
    def largestPalindrome(self, n: int) -> int:

        if n == 1:
            return 9

        upper = 10**n - 1
        lower = 10**(n-1)

        for i in range(upper, lower-1, -1):

            s = str(i)
            p = int(s + s[::-1])

            for j in range(upper, int(p**0.5)-1, -1):

                if p % j == 0:
                    k = p // j

                    if lower <= k <= upper:
                        return p % 1337
