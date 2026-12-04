from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        indegree = {node:0 for node in range(numCourses)}
        graph = defaultdict(list)
        

        for n1,n2 in prerequisites:
            graph[n2].append(n1)
            graph[n1]
        for node in graph:
            for neigh in graph[node]:
                indegree[neigh]+=1
        queue  = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)
        result = []
        while queue:
            node = queue.popleft()
            result.append(node)

            for neigh in graph[node]:
                indegree[neigh] -=1

                if indegree[neigh] == 0:
                    queue.append(neigh)
        return True if len(result) == numCourses else False




       
        