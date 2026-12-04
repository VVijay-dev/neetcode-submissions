class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        queue = deque()
        Row,Col = len(grid),len(grid[0])
        visited = set()
        fresh = 0

        for r in range(Row):
            for c in range(Col):
                if grid[r][c] == 2:
                    queue.append([r,c])
                    visited.add((r,c))
                elif grid[r][c] == 1:
                    fresh += 1

        def addCell(r,c):
            nonlocal fresh
            if r < 0 or c < 0 or r == Row or c == Col or grid[r][c] == 0 or (r,c) in visited:
                return
            visited.add((r,c))
            queue.append([r,c])
            fresh -= 1

        minutes = 0
        while queue and fresh > 0:
            for i in range(len(queue)):
                r,c = queue.popleft()


                addCell(r+1,c)
                addCell(r-1,c)
                addCell(r,c+1)
                addCell(r,c-1)
            minutes += 1

        return minutes if fresh == 0 else -1
        