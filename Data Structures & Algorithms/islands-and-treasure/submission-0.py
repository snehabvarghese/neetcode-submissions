from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        inf=2**31-1
        q=deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==0:
                    q.append((i,j))
        while q:
            r,c=q.popleft()
            dr=[-1,0,1,0]        
            dc=[0,1,0,-1]
            
            for i in range(4):
                new_r=r+dr[i]
                new_c=c+dc[i]

                if new_r>=0 and new_c>=0 and new_r<len(grid) and new_c<len(grid[0]) and grid[new_r][new_c]!=-1 and grid[new_r][new_c]==inf:
                    grid[new_r][new_c]=grid[r][c] +1
                    q.append((new_r,new_c))
        
                
