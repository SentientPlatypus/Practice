class Solution:
    def uniquePathsTAB(self, m: int, n: int) -> int:

        dp = [[0] * n for _ in range(m)]  #dp[r][c] = number of ways to get to cell r,c

        dp[0][0] = 1
        print(dp)
        for r in range(m):
            for c in range(n):
                if (r, c) == (0,0):
                    continue

                top = dp[r - 1][c] if r > 0 else 0
                left = dp[r][c - 1] if c > 0 else 0

                dp[r][c] = top + left

        print(dp)
        return dp[m - 1][n - 1]

    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}
        memo[(0,0)] = 1

        def M(r, c):
            if r < 0 or c < 0:
                return 0
            if (r, c) in memo:
                return memo[(r, c)]
            
            res =  M(r - 1, c) + M(r, c - 1)
            memo[(r, c)] = res
            return res
        
        return M(m - 1, n - 1)
        
