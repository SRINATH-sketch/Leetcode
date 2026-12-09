class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo={}
        def paths(i,j):
            nonlocal c
            if(i<0 or i>=n or j<0 or j>=m):
                return 0

            if((i,j) in memo):
                return memo[(i,j)]
            
            if(i==n-1 and j==m-1):
                # c+=1
                # return
                return 1
            
            #solution[i][j]=1
            #paths(i+1,j)
            #paths(i,j+1)
            #solution[i][j]=0

            memo[(i,j)]=paths(i+1,j)+paths(i,j+1)
            return memo[(i,j)]

        #solution=[[0]*m for i in range(n)]
        c=0
        return paths(0,0)