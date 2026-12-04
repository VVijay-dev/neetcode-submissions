class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        Row,Col = len(grid),len(grid[0])
        fruits = 0
        queue = deque()
        visited = set()
        for r in range(Row):
            for c in range(Col):
                if grid[r][c] == 2:
                    queue.append((r,c))
                    visited.add((r,c))
                if grid[r][c] == 1:
                    fruits +=1
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        minutes = 0
        
        while queue and fruits > 0:

            for i in range(len(queue)):
                r, c = queue.popleft()


                for dr,dc in directions:
                    nr,nc = r+dr,c+dc
                    
                    if nr >= Row or nc>= Col or nr <0 or nc <0:
                        continue
                    if grid[nr][nc] == 0:
                        continue
                    
                    if (nr,nc) in visited:
                        continue
                    visited.add((nr,nc))
                    queue.append((nr,nc))
                    fruits-=1

            minutes+=1
        return minutes if fruits == 0 else -1



        
        