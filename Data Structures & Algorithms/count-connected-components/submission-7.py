from collections import defaultdict
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        rank = [0] *n
        par = [i for i in range(n)]

        def find(node):
            if node == par[node]:
                return node
            par[node] =  find(par[node]) 
            return par[node]
        
        def union(n1,n2):
            pu = find(n1)
            pv = find(n2)
            if pu == pv:
                return 0
            if rank[pu] < rank[pv]:
                par[pu] = pv
            elif rank[pv] < rank[pu]:
                par[pv] = pu
            else:
                par[pu] = pv
                rank[pv]+=1
            return 1
        res  = n
        for n1,n2 in edges:
            res-= union(n1,n2)
        return res

                



