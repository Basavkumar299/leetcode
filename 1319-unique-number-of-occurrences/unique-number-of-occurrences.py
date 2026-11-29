class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count={}
        for num in arr:
            if num in count:
                count[num]+=1
            else:
                count[num]=1
        nums=[]
        for num in count.values():
            if num in nums:
                return False
            else:
                nums.append(num)
        return True
        