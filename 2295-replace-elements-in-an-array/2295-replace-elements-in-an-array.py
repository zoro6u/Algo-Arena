from typing import List

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {v: i for i, v in enumerate(nums)}      # value -> index
        for old, new in operations:
            i = pos.pop(old)                          # old is guaranteed to exist
            nums[i] = new
            pos[new] = i                              # new takes over the same slot
        return nums