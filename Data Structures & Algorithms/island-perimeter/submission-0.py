class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        stack = []


        ROWS = len(grid)
        COLS = len(grid[0])

        visited = set()

        def dfs(row, col):
            total = 0

            stack.append((row, col)) 

            while stack:
                c_row, c_col = stack.pop()

                if (c_row, c_col) in visited:
                    continue

                if c_row < 0 or c_col < 0 or c_row >= ROWS or c_col >= COLS or grid[c_row][c_col] == 0:
                    total += 1
                    continue

                visited.add((c_row, c_col)) 

                stack.append((c_row + 1, c_col))
                stack.append((c_row - 1, c_col))
                stack.append((c_row, c_col + 1))
                stack.append((c_row, c_col - 1 ))  
            return total

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1 and (row, col) not in visited:
                    perimeter = dfs(row,col)

        return perimeter