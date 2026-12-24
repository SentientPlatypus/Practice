class Solution:
    def minPathSumTAB(self, grid: list[list[int]]) -> int:

        #grid is M x N. 
        M = len(grid)
        N = len(grid[0])

        dp = [[10000000] * N for _ in range(M)]

        dp[0][0] = grid[0][0]

        for r in range(M):
            for c in range(N):
                if (r,c) == (0,0): 
                    continue

                top = dp[r - 1][c] if r > 0 else float('inf')
                left = dp[r][c - 1] if c > 0 else float('inf')

                dp[r][c] = grid[r][c] + min(top, left)
        
        return dp[M - 1][N - 1]

    def minPathSum(self, grid: list[list[int]]) -> int:

        M = len(grid)
        N = len(grid[0])

        memo = {} 
        memo[(0,0)] = grid[0][0]

        def F(r:int, c:int):
            if r < 0 or c < 0:
                return float('inf')
            
            if (r,c) in memo:
                return memo[(r,c)]

            top = F(r - 1, c)
            left = F(r, c - 1)

            res = grid[r][c] + min(top, left)
            memo[(r,c)] = res
            return res
        
        return F(M - 1, N - 1)
                
