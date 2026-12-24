class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        ROWS = len(grid)
        COLS = len(grid[0])

        max_area = 0 

        visited = set()

        directions = [ (0,1), (0,-1), (1, 0), (-1,0) ]
        def bfs(row, col):
            
            queue = deque([ (row,col)] )
            visited.add((row, col))

            area = 0

            while queue:
                cur_row, cur_col = queue.popleft()
                area += 1
                
                for i, j in directions:
                    nr, nc = cur_row + i, cur_col + j

                    if nr < 0 or nr >= ROWS or \
                        nc < 0 or nc >= COLS or \
                        (nr, nc) in visited or grid[nr][nc] != 1:
                        continue

                    queue.append( (nr, nc) )
                    visited.add( (nr, nc) ) 
            return area

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1 and (row, col) not in visited:
                    area = bfs(row, col)
                    max_area = max(max_area, area)
        return max_area


        