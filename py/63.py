class Solution:
    def uniquePathsWithObstaclesTABULATION(self, obstacleGrid: list[list[int]]) -> int:
        M = len(obstacleGrid)
        N = len(obstacleGrid[0])

        dp = [[0] * N for _ in range(M)] #dp[r][c] = number of ways to get to position (r,c) without going through an obstacle

        dp[0][0] = 1 if not obstacleGrid[0][0] else 0

        for r in range(M):
            for c in range(N):

                if (r, c) == (0,0) or obstacleGrid[r][c]:
                    continue
                
                top = dp[r - 1][c] if r > 0 and  not obstacleGrid[r - 1][c] else 0
                left = dp[r][c - 1] if c > 0 and not obstacleGrid[r][c - 1] else 0

                dp[r][c] = top + left
        
        return dp[M - 1][N - 1]

    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        M = len(obstacleGrid)
        N = len(obstacleGrid[0])

        memo = {} #memo[(r,c)] = number of ways to get to position (r,c) without going through an obstacle

        memo[(0,0)] = 1 if not obstacleGrid[0][0] else 0

        def F(r:int, c:int):
            if obstacleGrid[r][c]:
                return 0
            
            if (r,c) in memo:
                return memo[(r, c)]

            top = F(r - 1, c) if r > 0 and  not obstacleGrid[r - 1][c] else 0
            left = F(r, c - 1) if c > 0 and not obstacleGrid[r][c - 1] else 0

            res = top + left
            memo[(r,c)] = res
            return res
        
        return F(M - 1, N - 1)

                
