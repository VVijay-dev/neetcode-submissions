from collections import defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        parent = list(range(n))
        rank = [0] *n
        component = n

        def find(node):
            if node == parent[node]:
                return node
            parent[node] = find(parent[node])
            return parent[node]
        def union(n1,n2):
            nonlocal component
            node1 = find(n1)
            node2 = find(n2)
            if node1 == node2:
                return False
            component -=1

            if rank[node1] < rank[node2]:
                parent[node1] = node2
            elif rank[node1] > rank[node2]:
                parent[node2] = node1
            else:
                parent[node2] = node1
                rank[node1]+=1
            return True
        if len(edges) > n-1:
            return False
        for n1 ,n2 in edges:
            if not union(n1,n2): return False
        return component == 1
        
