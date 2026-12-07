class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        r, c = len(grid), len(grid[0])
        INF = 2**31-1
        direction = [(-1,0),(1,0), (0, -1), (0, 1)]

        def valid(i,j):
            return (0 <= i < r and 0 <= j < c) and (grid[i][j] != -1)
        
        q = []
        visited = set()
        for i in range(r):
            for j in range(c):
                if grid[i][j] == 0:
                    q.append((i,j))
                    visited.add((i,j))
        q.append(("$", "$"))
        counter = 0
        while q:
            i,j = q.pop(0)
            
            if i == "$":
                counter += 1
                if q:
                    q.append(("$", "$"))
                continue
                
            
            grid[i][j] = counter
            for x, y in direction:
                ni, nj = x+i, y+j
                if valid(ni,nj) and (ni,nj) not in visited:
                    q.append((ni,nj))
                    visited.add((ni,nj))
        

        