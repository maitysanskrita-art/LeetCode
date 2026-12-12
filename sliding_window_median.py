
import heapq
from collections import defaultdict

class Solution:
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:

        small = []  # Max heap (negative values)
        large = []  # Min heap
        delayed = defaultdict(int)

        small_size = 0
        large_size = 0
        result = []

        def prune_small():
            while small and delayed[-small[0]]:
                num = -heapq.heappop(small)
                delayed[num] -= 1

        def prune_large():
            while large and delayed[large[0]]:
                num = heapq.heappop(large)
                delayed[num] -= 1

        def balance():
            nonlocal small_size, large_size

            if small_size > large_size + 1:
                prune_small()
                num = -heapq.heappop(small)
                heapq.heappush(large, num)
                small_size -= 1
                large_size += 1

            elif small_size < large_size:
                prune_large()
                num = heapq.heappop(large)
                heapq.heappush(small, -num)
                large_size -= 1
                small_size += 1

        def add(num):
            nonlocal small_size, large_size

            if not small or num <= -small[0]:
                heapq.heappush(small, -num)
                small_size += 1
            else:
                heapq.heappush(large, num)
                large_size += 1

            balance()

        def remove(num):
            nonlocal small_size, large_size

            delayed[num] += 1

            if num <= -small[0]:
                small_size -= 1
                if num == -small[0]:
                    prune_small()
            else:
                large_size -= 1
                if large and num == large[0]:
                    prune_large()

            balance()

        def get_median():
            if k % 2:
                return float(-small[0])

            return (-small[0] + large[0]) / 2

        for i in range(k):
            add(nums[i])

        for i in range(k, len(nums)):
            result.append(get_median())

            remove(nums[i-k])
            add(nums[i])

        result.append(get_median())

        return result
