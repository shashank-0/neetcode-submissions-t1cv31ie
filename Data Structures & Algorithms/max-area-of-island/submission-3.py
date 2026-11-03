class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows,cols=len(grid),len(grid[0])
        dir=[[1, 0], [-1, 0], [0, 1], [0, -1]]
        ma=0
        vis=set()

        def dfs(r,c):
            if (r<0 or c<0 or r>=rows or c>=cols or grid[r][c]==0 or (r,c) in vis):
                return 0
            vis.add((r,c))
            return (1 + dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+1) + dfs(r,c-1))

            


        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1 and (r,c) not in vis:
                    ma=max(dfs(r,c),ma)
        return ma