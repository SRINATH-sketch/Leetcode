class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m=len(land)
        n=len(land[0])
        result=[]

        def dfs(i,j):
            if(i<0 or j<0 or i>=m or j>=n or land[i][j]==0):
                return

            land[i][j]=0

            nonlocal minr,minc,maxr,maxc

            minr=min(minr,i)
            minc=min(minc,j)
            maxr=max(maxr,i)
            maxc=max(maxc,j)

            dfs(i+1,j)
            dfs(i-1,j)
            dfs(i,j+1)
            dfs(i,j-1)

        for i in range(m):
            for j in range(n):
                if(land[i][j]==1):
                    minr=maxr=i
                    minc=maxc=j

                    dfs(i,j)

                    result.append([minr,minc,maxr,maxc])

        return result