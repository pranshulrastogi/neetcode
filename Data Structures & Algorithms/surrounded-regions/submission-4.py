class Solution:
    def solve(self, board: List[List[str]]) -> None:
        r, c = len(board), len(board[0])

        def valid(i,j):
            return 0 <= i <= r-1 and 0 <= j <= c-1 

        visited = set()

        def dfs(i,j):
            # print(f"{i})
            if (i,j) in visited:
                return True
            elif not valid(i,j):
                return False
            else:
                # print("addding ")
                visited.add((i,j))
                # board[i][j] = 'X'
                res = True
                for x, y in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    ni, nj = i+x, j+y
                    if valid(ni,nj) and board[ni][nj] == 'O' and (ni,nj) not in visited:
                        # res = res and dfs(ni,nj)
                        dfs(ni,nj)
                # if not res:
                #     # print(f"returning back to o - {i=}{j=}")
                #     board[i][j] = 'O'
                return res
        
        for i in range(r):
            for j in range(c):
                if (i == 0 or j == 0 or i == r-1 or j == c-1) and board[i][j] == 'O':
                    # print(f"{i=}{j=}")
                    dfs(i,j)
                    # print(visited)
        
        for i in range(r):
            for j in range(c):
                if (i,j) not in visited and board[i][j] == 'O':
                    board[i][j] = 'X'