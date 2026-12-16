class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows,cols=len(grid),len(grid[0])
        q=deque()
        fresh=0

        def chkNei(r,c):
            nonlocal fresh
            if (r<0 or r==rows or c<0 or c==cols or grid[r][c]!=1):
                return
            grid[r][c]=2
            q.append([r,c])
            fresh-=1


        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==2:
                    q.append([r,c])
                elif grid[r][c]==1:
                    fresh+=1
        

        mins=0
        while q and fresh>0:
            for _ in range(len(q)):
                r,c=q.popleft()

                chkNei(r+1,c)
                chkNei(r-1,c)
                chkNei(r,c+1)
                chkNei(r,c-1)

            mins+=1
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    return -1
        return mins if fresh==0 else -1