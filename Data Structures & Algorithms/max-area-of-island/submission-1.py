class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        ROWS = len(grid)
        COLS = len(grid[0])

        DIRECTIONS = [ (0, 1), ( 0, -1), ( -1, 0), (1, 0)] 


        # use BFS to add up area
        max_area = 0 
        visited = set()
        def dfs(r, c):
            
            stack = [ (r,c)]
            visited.add( (r, c) )
            area = 1
            while stack:
                row, col = stack.pop()

                for dr, dc in DIRECTIONS:
                    nr, nc = row + dr, col + dc

                    if nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or (nr, nc) in visited or grid[nr][nc] == 0:
                        continue
                    
                    area += 1
                    stack.append((nr, nc))
                    visited.add((nr, nc)) 

            return area



        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1 and (row, col) not in visited:
                    max_area = max( dfs(row, col), max_area)
        
        return max_area


        