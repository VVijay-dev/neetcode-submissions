class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = list(range(len(edges)))
        print(parent)
        rank = [0] * len(edges)
        n = len(edges)

        def find(node):
            if node == parent[node]:
                return node
            parent[node] = find(parent[node])
            return parent[node]
        def union(node1,node2):
            n1 = find(node1)
            n2 = find(node2)
            if n1 == n2:
                return True
            if rank[n1] < rank[n2]:
                parent[n1] = n2
            elif rank[n2] < rank[n1]:
                parent[n2] = n1
            else:
                parent[n2] = n1
                rank[n1]+=1
            return False
        for n1,n2 in edges:
            if not union(n1-1,n2-1):
                continue
            else:
                return [n1,n2]
        



        