class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        d = {}
        for i in range(1, n+1):
            d[i] = []
        for i,j, t in times:
            d[i].append((j,t))
        import heapq

        heap = []
        # for j,t in d[k]:
        #     val = (t, k, j)
        #     heap.append(val)
        heapq.heapify(heap)

        visited = set()
        cost = [float('inf') for i in range(n+1)]
        cost[k], cost[0] = 0, 0

        heapq.heappush(heap, (0, k))
        dist = 0
        
        while heap:
            w1, n1 = heapq.heappop(heap)
            if n1 in visited:
                continue
            visited.add(n1)
            dist = w1
            # print(d[n1])
            for n2, w2 in d[n1]:
                if n2 not in visited:
                    heapq.heappush(heap, (w1+w2, n2))
        if len(visited) == n:
            return dist
        # print(f"{visited=}")
        return -1



        
            
        