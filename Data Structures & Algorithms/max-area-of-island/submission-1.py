class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        r, c = len(grid), len(grid[0])

        def valid(i,j):
            return 0 <= i < r and 0 <=j < c
        direction = [(-1,0), (1,0), (0, -1), (0, 1)]

        def dfs(i,j, area):
            if not valid(i,j):
                return area
            if (i,j) in visited:
                return area
            visited.add((i,j))
            area += 1
            for x, y in direction:
                ni,nj = i+x, j+y
                if valid(ni,nj) and (ni,nj) not in visited and grid[ni][nj] == 1:
                    area = dfs(ni,nj,area)
            return area
        ans = 0
        for i in range(r):
            for j in range(c):
                if grid[i][j] == 1:
                    ans = max(ans, dfs(i,j,0))
        return ans