class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        N = len(coins)
        dp = [0] * (amount + 1) #dp[amount] yields combinations to get that amount

        dp[0] = 1

        for coin in coins:
            for amt in range(coin, amount + 1):
                dp[amt] += dp[amt - coin]
        
        return dp[amount]



    def changeMemo(self, amount: int, coins: list[int]) -> int:
        memo = {} #memo[(i, amt)] returns the number of combinations to make up that amount. using coints up to index i.

        def M(i:int, amt: int):
            if i >= len(coins) or amt < 0:
                return 0
            
            if amt == 0:
                return 1

            if (i, amt) in memo:
                return memo[(i, amt)]
            
            use = M(i, amt - coins[i])
            skip = M(i + 1, amt)

            res = use + skip
            memo[(i, amt)] = res
            return res
        
        return M(0, amount)
            
