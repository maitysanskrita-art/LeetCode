
class Solution:
    def findRadius(self, houses: list[int], heaters: list[int]) -> int:

        houses.sort()
        heaters.sort()

        radius = 0

        for house in houses:

            left = 0
            right = len(heaters) - 1

            while left <= right:

                mid = (left + right) // 2

                if heaters[mid] < house:
                    left = mid + 1
                else:
                    right = mid - 1

            # Distance to nearest heater on left
            left_dist = float('inf')
            if right >= 0:
                left_dist = house - heaters[right]

            # Distance to nearest heater on right
            right_dist = float('inf')
            if left < len(heaters):
                right_dist = heaters[left] - house

            nearest = min(left_dist, right_dist)

            radius = max(radius, nearest)

        return radius
