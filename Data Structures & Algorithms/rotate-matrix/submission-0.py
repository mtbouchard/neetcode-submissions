class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # 0 0 -> 0 1 
        # 0 1 -> 1 0 
        # 2 2 -> 2 2

        matrix[:] = zip(*matrix[::-1])