class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        grid = heights
        result = []
        r, c = len(heights), len(heights[0])
        visited = set()
        p, a = set(), set()
        def valid(i,j):
            return 0 <= i < r and 0 <= j < c
        
        def pacific(i,j):
            return i < 0 or j < 0
        
        def atlantic(i,j):
            return i >= r or j >= c

        def dfs(i,j):
            if not valid(i,j):
                return
            visited.add((i,j))
            # print(f"{i=}{j=}")
            result = ""
            for x, y in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                ni,nj = i+x, j+y
                if valid(ni,nj) and (ni,nj) not in visited and grid[ni][nj] <= grid[i][j]:
                    result = dfs(ni,nj)
                    # print(f"{i=}{j=}{result=}")
                    if 'p' in result and (i,j) not in p:
                        p.add((i,j))
                        result += "p"
                    if 'a' in result and (i,j) not in a:
                        a.add((i,j))
                        result += "a"
                elif not valid(ni,nj):
                    if pacific(ni,nj) and (i,j) not in p:
                        # print(f"{i=}{j=} adding to p - validni")
                        p.add((i,j))
                        result += "p"
                    if atlantic(ni,nj) and (i,j) not in a:
                        # print(f"{i=}{j=} adding to a - validni")
                        a.add((i,j))
                        result += "a"
                elif (ni,nj) in visited and grid[ni][nj] <= grid[i][j]:
                    if (ni,nj) in p and (i,j) not in p:
                        # print(f"{i=}{j=}adding to p")
                        p.add((i,j))
                        result += 'p'
                    if (ni,nj) in a and (i,j) not in a:
                        # print(f"{i=}{j=} adding to a")
                        a.add((i,j))
                        result += "a"
                if "p" in result and "a" in result:
                    break
            # print(f"{i=}{j=}{result=}")
            return result

        for i in range(r):
            for j in range(c):
                if (i,j) not in visited:
                    result = dfs(i,j)
        print(f"{p=}{a=}")
        ans = p.intersection(a)
        return list(ans)

        