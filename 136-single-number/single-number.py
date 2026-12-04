class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result=0
        n=len(nums)
        i=0
        while i<n:
            result^=nums[i]
            i=i+1
        return result