
class Solution:
    def findSubstringInWraproundString(self, p: str) -> int:
        count = [0] * 26
        curr = 0

        for i in range(len(p)):
            if i > 0 and (ord(p[i]) - ord(p[i-1]) == 1 or
                          p[i-1] == 'z' and p[i] == 'a'):
                curr += 1
            else:
                curr = 1

            index = ord(p[i]) - ord('a')
            count[index] = max(count[index], curr)

        return sum(count)
