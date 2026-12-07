class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        counter = 0
        output = 0
        for num in nums:
            if num == 1:
                counter += 1
            else:
                counter = 0
            output=max(output,counter)
        return output

        