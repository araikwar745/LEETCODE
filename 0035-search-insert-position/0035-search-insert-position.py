class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        n=len(nums)
        lb=n
        l,h=0,n-1
        while l<=h:
            m=l+(h-l)//2
            if nums[m]>=target:
                lb=m
                h=m-1
            else:
                l=m+1
        return lb