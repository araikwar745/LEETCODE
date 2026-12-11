class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        if not matrix or not matrix[0]:
            return []
        res=[]
        
        u=0
        l=0
        r=len(matrix[0])-1
        d=len(matrix)-1
        while l<=r and u<=d:
            for i in range(l,r+1):
                res.append(matrix[u][i])
            u+=1
            for i in range(u,d+1):
                res.append(matrix[i][r])
            r-=1
            if u<=d:
                for i in range(r,l-1,-1):
                    res.append(matrix[d][i])
                d-=1
            if l<=r:
                for i in range(d,u-1,-1):
                    res.append(matrix[i][l])
                l+=1
        return res