class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n=len(nums)
        maxi=float("-inf")
        t=0
        for i in range(n):
            t+=nums[i]
            maxi=max(maxi,t)
            if t<0:
                t=0
        return maxi