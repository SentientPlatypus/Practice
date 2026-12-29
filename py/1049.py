class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        memo = {}

        def M(i: int, s: int):
            if i == len(stones):
                return abs(s)
            
            if (i, s) in memo:
                return memo[(i, s)]

            res = min(M(i + 1, s - stones[i]), M(i + 1, s + stones[i]))
            memo[(i, s)] = res
            return res
        
        return M(0, 0)
        
