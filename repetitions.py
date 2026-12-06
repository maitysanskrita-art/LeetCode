
class Solution:
    def getMaxRepetitions(self, s1: str, n1: int, s2: str, n2: int) -> int:

        if n1 == 0:
            return 0

        index = 0
        count = 0
        seen = {}

        s1_count = 0

        while s1_count < n1:

            s1_count += 1

            for ch in s1:
                if ch == s2[index]:
                    index += 1

                    if index == len(s2):
                        index = 0
                        count += 1

            if index in seen:
                prev_s1, prev_count = seen[index]

                cycle_s1 = s1_count - prev_s1
                cycle_count = count - prev_count

                remaining = n1 - s1_count

                cycles = remaining // cycle_s1

                s1_count += cycles * cycle_s1
                count += cycles * cycle_count

            else:
                seen[index] = (s1_count, count)

        return count // n2
