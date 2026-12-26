class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = [0] #prefix[i] is the prefix sum containing the first I things. 

        for n in nums:
            prefix.append(prefix[-1] + n)

        res = 0
        seenPrefixes = {0: 1}# seenPrefixes[prefix] = frequency seen so far

        for i in range(len(nums)):
            #so prefix[i + 1] contains position i.

            curPrefixSum = prefix[i + 1]
            target = curPrefixSum - k

            res += seenPrefixes.get(target, 0)
            seenPrefixes[curPrefixSum] = seenPrefixes.get(curPrefixSum, 0) + 1
        
        return res

