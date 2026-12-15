class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        d = {}
        for ei, ej in edges:
            if d.get(ei) is None:
                d[ei] = []
            if d.get(ej) is None:
                d[ej] = []
            d[ei].append(ej)
            d[ej].append(ei)
        
        visited = set()
        critical = set()
        n = len(edges)

        def dfs(i):
            if i in visited:
                return
            visited.add(i)
            if d.get(i) is None:
                return
            for j in d[i]:
                dfs(j)




        for k,v in d.items():
            if len(v) == 1:
                critical.add((k,v[0]))
                critical.add((v[0],k))
        for ei, ej in edges[::-1]:
            if (ei,ej) not in critical:
                d[ei].remove(ej)
                d[ej].remove(ei)
                dfs(1)
                if len(visited) == n:
                    return [ei,ej]
                d[ei].append(ej)
                d[ej].append(ei)
                visited = set()
        return []
        