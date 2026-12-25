class NumMatrix:

    def __init__(self, matrix: list[list[int]]):
        M = len(matrix)
        N = len(matrix[0])

        self.prefix = [[0] * (N + 1) for _ in range(M + 1)]
        prefix = self.prefix
        for r in range(M):
            for c in range(N):
                prefix[r + 1][c + 1] = (
                    matrix[r][c]
                    + prefix[r][c + 1]
                    + prefix[r + 1][c]
                    - prefix[r][c]
                )


    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        prefix = self.prefix
        return (
            prefix[row2 + 1][col2 + 1]
            - prefix[row1][col2 + 1]
            - prefix[row2 + 1][col1]
            + prefix[row1][col1]
        )
        



# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)
