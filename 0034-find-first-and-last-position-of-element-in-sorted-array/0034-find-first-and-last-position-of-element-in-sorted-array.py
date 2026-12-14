class Solution:
    def f2(self, nums, target):
        e = -1
        l, h = 0, len(nums) - 1
        while l <= h:
            m = l + (h - l) // 2
            if nums[m] == target:
                e = m
                l = m + 1
            elif nums[m] > target:
                h = m - 1
            else:
                l = m + 1
        return e

    def f1(self, nums, target):
        s = -1
        l, h = 0, len(nums) - 1
        while l <= h:
            m = l + (h - l) // 2
            if nums[m] == target:
                s = m
                h = m - 1
            elif nums[m] < target:
                l = m + 1
            else:
                h = m - 1
        return s

    def searchRange(self, nums: list[int], target: int) -> list[int]:
        if not nums:
            return [-1, -1]
        ff = self.f1(nums, target)
        ll = self.f2(nums, target)
        return [ff, ll]
