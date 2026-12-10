class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hm={}
        for i in range(len(nums)):
            r=target-nums[i]
            if r in hm:
                return [i,hm[r]]
            hm[nums[i]]=i