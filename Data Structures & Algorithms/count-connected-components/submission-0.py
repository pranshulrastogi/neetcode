class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        d = {}
        for i,j in edges:
            if not d.get(i):
                d[i] = []
            if not d.get(j):
                d[j] = []
            d[i].append(j)
            d[j].append(i)
        
        visited = set()

        def dfs(i):
            if i in visited:
                return
            visited.add(i)
             
            if not d.get(i):
                return
            for j in d[i]:
                if j not in visited:
                    dfs(j)
        
        ans = 0
        for i in range(n):
            if i not in visited:
                dfs(i)
                print(f"{i=}, {visited=}")
                ans += 1
        return ans



        