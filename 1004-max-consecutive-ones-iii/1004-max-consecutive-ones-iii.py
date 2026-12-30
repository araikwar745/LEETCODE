class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        n=len(nums)
        r=0
        l=0
        maxi=0
        zero=0
        while r<n:
            if nums[r]==0:
                zero+=1
            if zero>k:
                if nums[l]==0:
                    zero-=1
                l+=1
            if zero<=k:
                maxi=max(maxi,r-l+1)
            r+=1
        return maxi