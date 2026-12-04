class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        result = []
        Row,Col = len(heights),len(heights[0])
        pac = [[False]*Col for _ in range(Row)]
        alt = [[False]*Col for _ in range(Row)]
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        visited = set()


        pacific = []
        atlantic = []

        for r in range(Row):
            pacific.append((r,0))
            atlantic.append((r,Col-1))
        
        for c in range(Col):
            pacific.append((0,c))
            atlantic.append((Row-1,c))
       

        def bfs(source,ocean):
            queue = deque(source)

            while queue:
                r,c = queue.popleft()
                ocean[r][c] = True

                for dr,dc in directions:
                    nr,nc = r+dr,c+dc

                    if 0 <= nr < Row and 0 <= nc < Col and not ocean[nr][nc] and heights[nr][nc] >= heights[r][c]:
                        queue.append((nr,nc))
        
        bfs(pacific,pac)
        bfs(atlantic,alt)

        for r in range(Row):
            for c in range(Col):
                if pac[r][c] and alt[r][c]:
                    result.append((r,c))
        return result






            