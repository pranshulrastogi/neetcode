class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {}
        for i,j in prerequisites:
            if not adj.get(i):
                adj[i] = {j}
            adj[i].add(j)
        visited = set()
        final_visited = set()
        def dfs(i):
            if i in visited:
                return False
            if i in final_visited:
                return True
            if not adj.get(i):
                return True
            visited.add(i)

            for j in list(adj.get(i)):
                v = dfs(j)
                if not v:
                    return False
            final_visited.add(i)
            visited.remove(i)
            return True
        
        for i, j in prerequisites:
            if i not in final_visited:
                a = dfs(i)
                if not a:
                    return False
        return True


        