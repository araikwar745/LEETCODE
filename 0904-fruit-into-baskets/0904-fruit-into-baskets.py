class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        n=len(fruits)
        l,r=0,0
        maxi=0
        mydic={}
        while r<n:
            mydic[fruits[r]]=mydic.get(fruits[r],0)+1
            if len(mydic)>2:
                mydic[fruits[l]]-=1
                if mydic[fruits[l]]==0:
                    del mydic[fruits[l]]
                l+=1
            if len(mydic)<=2:
                maxi=max(maxi,r-l+1)
            r+=1
        return maxi