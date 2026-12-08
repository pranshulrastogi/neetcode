class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:


        r, c = len(grid), len(grid[0])
        q = []
        visited = set()

        def valid(i,j):
            return 0 <= i < r and 0 <= j < c and grid[i][j] != 0
        count = 0
        for i in range(r):
            for j in range(c):
                if grid[i][j] == 2:
                    q.append((i,j))
                    visited.add((i,j))
                if grid[i][j]:
                    count += 1
        q.append(("$", "$"))
        ans = 0
        while q:
            i,j = q.pop(0)
            if i == "$":
                if q:
                    ans += 1
                    q.append(("$", "$"))
                continue
            for x, y in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = i+x, j+y
                if valid(nx, ny) and (nx, ny) not in visited:
                    q.append((nx, ny))
                    visited.add((nx, ny))
        if len(visited) != count:
            return -1
        return ans
        