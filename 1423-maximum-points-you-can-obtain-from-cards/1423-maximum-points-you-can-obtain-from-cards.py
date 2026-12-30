class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        n=len(cardPoints)
        ls=sum(cardPoints[:k])
        maxi=ls
        rs=0
        ri=n-1
        for i in range(k-1,-1,-1):
            ls-=cardPoints[i]
            rs+=cardPoints[ri]
            ri-=1
            maxi=max(maxi,ls+rs)
        return maxi