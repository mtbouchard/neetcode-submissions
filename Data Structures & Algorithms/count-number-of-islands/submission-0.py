class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        N = len(grid)
        M = len(grid[0])

        num_islands = 0

        directions = [ [0,1], [0,-1], [1,0], [-1,0]] 

        def bfs(r,c):
            if r < 0 or c < 0 or r >= N or c >= M or (r,c) in visited or grid[r][c] == '0':
                return
            visited.add((r,c))
            for row, col in directions:
                 nr, nc = row + r, col + c
                 bfs(nr, nc)


        visited = set()

        for i in range(N):
            for j in range(M):
                if grid[i][j] == '1' and (i, j) not in visited:
                    num_islands += 1
                    bfs(i, j)

        return num_islands