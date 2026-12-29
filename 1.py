from typing import List

class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        result = []
        total = 0

        for i in range(len(nums)):
            total = total + nums[i]
            result.append(total)

        return result