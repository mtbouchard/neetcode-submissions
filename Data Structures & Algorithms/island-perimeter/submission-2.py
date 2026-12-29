class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:


        ROWS = len(grid)
        COLS = len(grid[0])
        visited = set()
        DIRECTIONS = [ (1, 0), (-1, 0), (0, -1), (0, 1) ] 

        def dfs(row, col):
            perimeter = 0
            stack = [(row, col)]
            visited.add((row, col))

            while stack:
                c_row, c_col = stack.pop()

                for dr, dc in DIRECTIONS:
                    nr, nc = c_row + dr, c_col + dc

                    if nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or grid[nr][nc] == 0:
                        perimeter += 1
                        continue

                    if (nr, nc) in visited:
                        continue
                
                    stack.append((nr, nc))
                    visited.add((nr, nc)) 

            return perimeter

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1 and (row, col) not in visited:
                    perimeter = dfs(row,col)

        return perimeter