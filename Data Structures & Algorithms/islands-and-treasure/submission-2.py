class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        Row,Col = len(grid),len(grid[0])
        visited = set()
        queue = deque()
        for r in range(Row):
            for c in range(Col):
                if grid[r][c] == 0:
                    queue.append((r,c))
                    visited.add((r,c))
        
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        dist = 0
        while queue:
            for i in range(len(queue)):
                r,c = queue.popleft()
                grid[r][c] = dist

                for dr,dc in directions:
                    nr,nc = r + dr,c+dc

                    if nr >= Row or nc >= Col or nr < 0 or nc< 0:
                        continue

                    if grid[nr][nc] == -1:
                        continue

                    if (nr,nc) in visited:
                        continue

                    visited.add((nr,nc))
                    queue.append((nr,nc))
            dist+=1



            
            





