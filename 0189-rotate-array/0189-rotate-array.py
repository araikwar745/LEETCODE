class Solution:
    def f(self,a:list[int],l:int,r:int):
        while l<r:
            a[l],a[r]=a[r],a[l]
            l+=1
            r-=1
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        k=k%n
        self.f(nums,0,n-k-1)
        self.f(nums,n-k,n-1)
        self.f(nums,0,n-1)