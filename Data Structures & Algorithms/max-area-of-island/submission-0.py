class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0
        visited = set()
        Row,Col = len(grid),len(grid[0])
        
        def isLand(r,c):
            nonlocal visited
            if (r < 0 or c < 0 or (r,c) in visited or 
            r == Row or c == Col or
             grid[r][c] != 1): 
                return 0
            
            
            res = 1
            visited.add((r,c))
            res+=isLand(r+1,c)
            res+=isLand(r-1,c)
            res+=isLand(r,c+1)
            res+=isLand(r,c-1)
            return res
        for r in range(Row):
            for c in range(Col):
                if grid[r][c] == 1 and (r,c) not in visited:
                    max_area = max(isLand(r,c),max_area)
        return max_area

