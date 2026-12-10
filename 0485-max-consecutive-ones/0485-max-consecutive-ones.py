class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        c=0
        mc=0
        for i in range(len(nums)):
            if nums[i]==1:
                c+=1
            else:
                mc=max(mc,c)
                c=0
        return max(mc,c)