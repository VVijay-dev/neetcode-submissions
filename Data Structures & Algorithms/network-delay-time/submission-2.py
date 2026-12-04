class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        visited = set()
        graph = collections.defaultdict(list)
        for src,trg,time in times:
            graph[src].append([time,trg])
        min_heap = [(0,k)]
        cost = [float("inf")] * (n+1)
        cost[k] = 0
        while min_heap:
            tm,node = heapq.heappop(min_heap)
            if node in visited:
                continue
            visited.add(node)
            if len(visited) == n:
                return tm
            for time,neigh in graph[node]:
                if neigh not in visited:

                    d = time + tm
                    if cost[neigh] > d:
                        cost[neigh] = d
                        heapq.heappush(min_heap,(d,neigh))
        return -1


        