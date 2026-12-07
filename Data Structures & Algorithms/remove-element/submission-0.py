class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        idx = []
        for i, num in enumerate(nums):
            if num == val:
                idx.append(i)
        for i in sorted(idx, reverse=True):
            del nums[i]
        return len(nums)
