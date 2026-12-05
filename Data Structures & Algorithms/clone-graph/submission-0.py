"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        node_dict = {}
        visited = set()
        def dfs(node):
            if not node:
                return node
            new = Node(val=node.val)
            visited.add(new.val)
            node_dict[new.val] = new
            # print(f"{visited=}")
            # print(new.val)
            # print(new.neighbors)

            for n in node.neighbors:
                if n.val in visited:
                    new.neighbors.append(node_dict[n.val])
                else:
                    new.neighbors.append(dfs(n))
            return new
        ans = dfs(node)
        # print(an)
        print(f"{ans=}")
        return ans
            
                

        