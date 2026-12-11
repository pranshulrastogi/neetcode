class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        d = {}
        for i,j in prerequisites:
            if not d.get(i):
                d[i] = set([j])
            else:
                d[i].add(j)
        
        visited = set()
        ans = []
        done = []

        def dfs(i):
            if i in done:
                return True
            if i in visited:
                return False
            
            visited.add(i)
            if not d.get(i):
                # print(f"appending d.get {i}")
                done.append(i)
                return True
            for j in d[i]:
                if not dfs(j):
                    return False
            # print(f"appending {i} to done after sucessful childs")
            done.append(i)
            return True
        
        for i in range(numCourses):
            if i not in d.keys() and i not in done:
                done.append(i)
            else:
                if not dfs(i):
                    return []
                # done += ans
                # visited = set()
        return done
