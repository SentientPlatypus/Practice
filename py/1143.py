class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {} #memo[(i,j)] represents the longest common subsequence with text[i:] and text2[j:]

        def M(i: int, j: int):
            if (i, j) in memo:
                return memo[(i, j)]

            suffix1 = text1[i:]
            suffix2 = text2[j:]

            res = 0
            if not (suffix1 and suffix2):
                res = 0
            elif text1[i] == text2[j]:
                res =  1 + M(i + 1, j + 1)
            else:
                res = max(M(i + 1, j), M(i, j + 1))
            
            memo[(i, j)] = res
            return res
        
        return M(0, 0)
