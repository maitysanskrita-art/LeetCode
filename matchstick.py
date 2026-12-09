
class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:

        total = sum(matchsticks)

        # Total must be divisible by 4
        if total % 4 != 0:
            return False

        target = total // 4

        # Sort in descending order
        matchsticks.sort(reverse=True)

        # Largest stick cannot exceed target
        if matchsticks[0] > target:
            return False

        sides = [0] * 4

        def backtrack(index):

            # All matchsticks are used
            if index == len(matchsticks):
                return True

            stick = matchsticks[index]

            for i in range(4):

                if sides[i] + stick <= target:

                    sides[i] += stick

                    if backtrack(index + 1):
                        return True

                    sides[i] -= stick

                # Avoid trying identical empty sides
                if sides[i] == 0:
                    break

            return False

        return backtrack(0)
