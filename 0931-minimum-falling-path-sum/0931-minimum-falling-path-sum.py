class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n=len(matrix)
        m=len(matrix[0])
        moves=[(1,-1),(1,0),(1,1)]
        memo=[[None]*m for i in range(n)]
        def dfs(row,col):
            if(memo[row][col] is not None):
                return memo[row][col]
            if(row==n-1):
                return matrix[row][col]
            best=float('inf')
            for dr,dc in moves:
                nr=dr+row
                nc=dc+col
                if(0<=nr<n and 0<=nc<m):
                    value=dfs(nr,nc)
                    best=min(value,best)
            memo[row][col]=matrix[row][col]+best
            return memo[row][col]
        answer=float('inf')
        for i in range(m):
            answer=min(answer,dfs(0,i))
        return answer