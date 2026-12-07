class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        return max((len(list(group)) for key, group in groupby(nums) if key != 0), default = 0)
        