class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        visited = set()
        d = {}
        for i in range(n):
            d[i] = []
        for i,j in edges:
            if j == 0:
                d[0].append(i)
            else:
                d[i].append(j)

        def dfs(i):
            if i in visited:
                return False

            visited.add(i)
            for j in d[i]:
                if not dfs(j):
                    return False
            return True
        
        if not dfs(0):
            return False
        # print("hello")
        if len(visited) != n:
            return False
        return True
        