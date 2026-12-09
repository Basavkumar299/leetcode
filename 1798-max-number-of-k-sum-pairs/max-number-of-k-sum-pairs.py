class Solution:
    def maxOperations(self, nums: List[int], key: int) -> int:
        count=0
        nums.sort()
        l=0
        r=len(nums)-1
        while l<r:
            target=nums[l]+nums[r]
            if target==key:
                l+=1
                r-=1
                count+=1
            elif target<key:
                l+=1
            else:
                r=r-1
        return count