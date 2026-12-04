from collections import deque
moves=[(-1,0),(1,0),(0,-1),(0,1)]
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n=len(grid)
        m=len(grid[0])
        visited=set()
        def bfs(i,j):
            queue=deque([(i,j)])
            while queue:
                row,col=queue.popleft()
                for dr,dc in moves:
                    nr=dr+row
                    nc=dc+col
                    if(0<=nr<n and 0<=nc<m):
                        if(grid[nr][nc]=="1" and (nr,nc) not in visited):
                            visited.add((nr,nc))
                            queue.append((nr,nc))
            return
        count=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if(grid[i][j]=="1" and (i,j) not in visited):
                    count+=1
                    bfs(i,j)
        return count