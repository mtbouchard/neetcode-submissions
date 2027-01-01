class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        ROWS = len(matrix)
        COLS = len(matrix[0])

        zero_rows = [1] * ROWS
        zero_cols = [1] * COLS

        # record zeros
        for row in range(ROWS):
            for col in range(COLS):
                if matrix[row][col] == 0:
                    zero_rows[row] = 0
                    zero_cols[col] = 0
        
        for row in range(ROWS):
            for col in range(COLS):
                if zero_rows[row] == 0 or zero_cols[col] == 0:
                    matrix[row][col] = 0
        