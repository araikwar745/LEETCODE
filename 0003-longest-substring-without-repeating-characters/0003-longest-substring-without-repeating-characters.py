class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n=len(s)
        mydic={}
        l,r=0,0
        maxi=0
        while r<n:
            if s[r] in mydic:
                l=max(l,mydic[s[r]]+1)
            maxi=max(maxi,r-l+1)
            mydic[s[r]]=r
            r+=1
        return maxi