from collections import deque
class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n=len(board)
        dice=[1,2,3,4,5,6]
        queue=deque([(1,0)])
        visited=set()
        visited.add(1)
        while queue:
            current,count=queue.popleft()
            for i in range(1,7):
                nextcell=current+i
                findrow=n-1-(nextcell-1)//n
                findcol=(nextcell-1)%n
                if((n-1-findrow)%2==1):
                    findcol=n-1-findcol
            
                if(board[findrow][findcol]!=-1):
                    nextcell=board[findrow][findcol]
                if(nextcell==n*n):
                    return count+1
                if(nextcell not in visited):
                    visited.add(nextcell)
                    queue.append((nextcell,count+1))
        return -1