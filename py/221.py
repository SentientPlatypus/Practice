class Solution:

    def maximalSquare(self, matrix: list[list[str]]) -> int:
        M = len(matrix)
        N = len(matrix[0])

        dp = [[0 if matrix[r][c] == "0" else 1 for c in range(N)]  for r in range(M)]
        res = 0

        for r in range(M):
            for c in range(N):
                if dp[r][c]:
                    top = dp[r - 1][c] if r != 0 else 0
                    topLeft = dp[r - 1][c - 1] if r != 0 and c != 0 else 0
                    left = dp[r][c - 1] if c != 0 else 0

                    dp[r][c] = 1 + min(top, topLeft, left)
                    res = max(res, dp[r][c])

        return res * res



        

