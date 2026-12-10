class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        l=len(nums)
        r=[0]*l
        p,n=0,1
        for i in range(l):
            if nums[i]>=0:
                r[p]=nums[i]
                p+=2
            else:
                r[n]=nums[i]
                n+=2
        return r