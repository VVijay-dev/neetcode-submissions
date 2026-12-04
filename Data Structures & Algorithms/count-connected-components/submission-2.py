from collections import defaultdict
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        graph = defaultdict(list)
        visited = set()
        count = 0
        for n1,n2 in edges:
            graph[n1].append(n2)
            graph[n2].append(n1)
       
        def dfs(node,visited):
            if node in visited:
                return 
            visited.add(node)
            for neigh in graph[node]:
                dfs(neigh,visited)
        for node in range(n):
            if node not in visited:
                dfs(node,visited)
                count+=1
        return count
            