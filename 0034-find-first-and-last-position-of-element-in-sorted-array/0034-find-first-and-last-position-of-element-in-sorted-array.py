class Solution:
    def upb(self,nums,target):
        ub=len(nums)
        l,h=0,len(nums)-1
        while l<=h:
            m=l+(h-l)//2
            if nums[m]>target:
                ub=m
                h=m-1
            else:
                l=m+1
        return ub
    def lowb(self,nums,target):
        lb=len(nums)
        l,h=0,len(nums)-1
        while l<=h:
            m=l+(h-l)//2
            if nums[m]>=target:
                lb=m
                h=m-1
            else:
                l=m+1
        return lb
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        s=self.lowb(nums,target)
        e=self.upb(nums,target)
        if s==len(nums) or nums[s]!=target:
            return [-1,-1]
        return [s,e-1]