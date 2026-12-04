class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:

        graph = collections.defaultdict(list)

        for s,t,p in flights:
            graph[s].append([p,t]) 
            graph[t] 
        print(graph)     
        queue = deque([[0,src]])
        steps  = 0
        visited = set()
        min_cost = [math.inf] * n
        while queue and steps <= k:
            for _ in range(len(queue)):
                dist,node = queue.popleft()
                
                
                for wei,neig in graph[node]:
                    if dist + wei >= min_cost[neig]:
                        continue

                    
                    queue.append([dist+wei,neig])
                    min_cost[neig]=dist+ wei
            steps+=1
        
        return -1  if min_cost[dst] == float("inf") else min_cost[dst] 
        