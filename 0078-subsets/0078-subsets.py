class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n=len(nums)
        t=1<<n
        r=[]
        for i in range(t):
            l=[]
            for j in range(n):
                if i&(1<<j):
                    l.append(nums[j])
            r.append(l)
        return r