class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        N = len(prices)

        memo = {} #memo[(i, canbuy)] is th emaximum profit we get starting from day i


        def M(i:int, canbuy:bool):
            if i >= N:
                return 0

            if (i, canbuy) in memo:
                return memo[(i, canbuy)]
            
            doNothingValue = M(i + 1, canbuy)

            if canbuy:
                buyValue = -prices[i] + M(i + 1, False)
                res = max(doNothingValue, buyValue)
            else:
                sellValue = prices[i] + M(i + 2, True)
                res = max(sellValue, doNothingValue)

            memo[(i, canbuy)] = res
            return res
        
        return M(0, True)
            

