class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        res = 0
        n = len(points)
        
        visited = set()
        min_heap = [(0,0)]
        while min_heap:
            dist,i = heapq.heappop(min_heap)

            if i in visited:
                continue
            visited.add(i)
            res+=dist
            xi,yi = points[i]
            for j in range(n):
                if j not in visited:
                    xj,yj = points[j]
                    d = abs(xi-xj)+abs(yi-yj)
                    heapq.heappush(min_heap,(d,j))
            
        return res
        
        

        