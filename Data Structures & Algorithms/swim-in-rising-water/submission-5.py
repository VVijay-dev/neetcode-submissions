class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        min_heap = [(grid[0][0],0,0)]
        Row,Col = len(grid),len(grid[0])
        directions = [(1,0),(0,-1),(-1,0),(0,1)]
        visited = {(0,0)}
    
        while min_heap:
            height,r,c = heapq.heappop(min_heap)
            if r == Row-1 and c == Col-1:
                return height
           
            for dr,dc in directions:
                nr,nc = r+dr,c+dc

                if 0 <= nr < Row and 0 <= nc < Col and (nr,nc) not in visited:
                    visited.add((nr,nc))
                   
                    
                    heapq.heappush(min_heap,(max(height,grid[nr][nc]),nr,nc))
        return -1




        