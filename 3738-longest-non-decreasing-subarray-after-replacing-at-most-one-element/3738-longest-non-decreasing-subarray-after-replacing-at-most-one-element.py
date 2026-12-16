from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1
        L = [1] * n                               # L[i]: non-decreasing run ending at i
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                L[i] = L[i - 1] + 1
        R = [1] * n                               # R[i]: non-decreasing run starting at i
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                R[i] = R[i + 1] + 1
        best = max(L)                             # no replacement
        for i in range(n):                        # replace nums[i] by the best possible value
            if i == 0:
                cand = 1 + R[1]
            elif i == n - 1:
                cand = L[n - 2] + 1
            elif nums[i - 1] <= nums[i + 1]:
                cand = L[i - 1] + 1 + R[i + 1]    # a value between the neighbours joins both runs
            else:
                cand = max(L[i - 1], R[i + 1]) + 1  # can only extend one side
            best = max(best, cand)
        return best