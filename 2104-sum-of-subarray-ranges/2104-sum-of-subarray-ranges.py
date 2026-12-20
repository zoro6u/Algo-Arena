from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def sum_of_extremes(better):          # sum of the max (or min) over all subarrays
            total = 0
            stack = []                        # indices; kept monotonic
            for i in range(n + 1):
                while stack and (i == n or better(nums[i], nums[stack[-1]])):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    # mid is the extreme for subarrays starting in (left, mid] and ending in [mid, i)
                    total += nums[mid] * (mid - left) * (i - mid)
                stack.append(i)
            return total

        # ties: ">=" on the left and ">" on the right so each subarray counts one owner
        big = sum_of_extremes(lambda a, b: a > b)       # pops when the new value is strictly larger
        small = sum_of_extremes(lambda a, b: a < b)
        return big - small