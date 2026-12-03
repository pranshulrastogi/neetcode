class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        r,c = len(grid), len(grid[0])

        def valid(i,j):
            return 0 <= i < r and 0 <= j < c

        visited = set()
        direction = [(-1,0), (1, 0), (0, -1), (0, 1)]

        def dfs(i,j):
            if not valid(i,j):
                return
            if (i,j) in visited:
                return 0
            visited.add((i,j))
            for x, y in direction:
                ni, nj = i+x, j+y
                if valid(ni,nj) and (ni,nj) not in visited and grid[ni][nj]=="1":
                    dfs(ni, nj)
        
        ans = 0
        for i in range(r):
            for j in range(c):
                if (i,j) not in visited and grid[i][j] == "1":
                    dfs(i,j)
                    # print(f"{visited=}")
                    ans += 1
        return ans

        