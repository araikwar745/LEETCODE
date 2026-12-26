class Solution:
    def f(self,i,t,candidates,target,r,s):
        if t==target:
            r.append(s.copy())
            return
        elif t>target:
            return
        if i>=len(candidates):
            return
        sum=t+candidates[i]
        s.append(candidates[i])
        self.f(i,sum,candidates,target,r,s)
        sum=t
        s.pop()
        self.f(i+1,sum,candidates,target,r,s)
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        r=[]
        self.f(0,0,candidates,target,r,[])
        return r