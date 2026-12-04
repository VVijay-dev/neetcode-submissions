class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        Row,Col  = len(grid),len(grid[0])
        visited = set()
        
        def isLand(r,c,visited):
            if r < 0 or c < 0 or (r,c) in visited or r == Row or c == Col or grid[r][c] != "1": 
                return 
            visited.add((r,c))
            isLand(r+1,c,visited)
            isLand(r-1,c,visited)
            isLand(r,c+1,visited)
            isLand(r,c-1,visited)
        
        for r in range(Row):
            for c in range(Col):
                if grid[r][c] == "1" and  (r,c) not  in visited:
                    count+=1
                    
                    isLand(r,c,visited)
        return count


        