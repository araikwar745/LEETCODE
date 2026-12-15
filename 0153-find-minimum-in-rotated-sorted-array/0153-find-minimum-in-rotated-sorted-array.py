class Solution:
    def findMin(self, nums: list[int]) -> int:
        mini=float("inf")
        l,h=0,len(nums)-1
        while l<=h:
            m=l+(h-l)//2
            if nums[m]<=nums[h]:
                mini=min(mini,nums[m])
                h=m-1
            else:
                mini=min(mini,nums[l])
                l=m+1
        return mini