class Solution:
    def rec(self,i,nums,memo):
        if i>=len(nums):
            return 0
        if i in memo:
            return memo[i]
        take=nums[i]+self.rec(i+2,nums,memo)
        not_take=self.rec(i+1,nums,memo)
        memo[i] = max(take, not_take)
        return memo[i]
        
    def rob(self, nums: list[int]) -> int:
        return self.rec(0,nums,{})
        