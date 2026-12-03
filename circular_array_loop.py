
class Solution:
    def circularArrayLoop(self, nums: List[int]) -> bool:
        n = len(nums)

        for i in range(n):
            if nums[i] == 0:
                continue

            slow = i
            fast = i
            direction = nums[i] > 0

            while True:
                slow = (slow + nums[slow]) % n

                if nums[slow] == 0 or (nums[slow] > 0) != direction:
                    break

                fast = (fast + nums[fast]) % n

                if nums[fast] == 0 or (nums[fast] > 0) != direction:
                    break

                fast = (fast + nums[fast]) % n

                if nums[fast] == 0 or (nums[fast] > 0) != direction:
                    break

                if slow == fast:
                    if slow == (slow + nums[slow]) % n:
                        break
                    return True

            # Mark visited elements
            j = i
            while nums[j] != 0 and (nums[j] > 0) == direction:
                next_index = (j + nums[j]) % n
                nums[j] = 0
                j = next_index

        return False
