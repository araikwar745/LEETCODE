class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        n=len(nums)
        if n<4:
            return []
        nums.sort()
        a=[]
        for i in range(n):
            if i>0 and nums[i]==nums[i-1]:
                continue
            for j in range(i+1,n):
                if j>i+1 and nums[j]==nums[j-1]:
                    continue
                k=j+1
                l=n-1
                while k<l:
                    t=nums[i]+nums[j]+nums[k]+nums[l]
                    if t==target:
                        a.append([nums[i],nums[j],nums[k],nums[l]])
                        k+=1
                        l-=1
                        while k<l and nums[k]==nums[k-1]:
                            k+=1
                        if k<l and nums[l]==nums[l+1]:
                            l-=1
                    elif t<target:
                        k+=1
                    else:
                        l-=1
        return a
