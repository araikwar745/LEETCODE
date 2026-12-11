class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        myset=set()
        l=0
        for i in range(len(nums)):
            myset.add(nums[i])
        for num in myset:
            if num-1 not in myset:
                c=1
                x=num
                while x+1 in myset:
                    c+=1
                    x+=1
                l=max(l,c)
        return l