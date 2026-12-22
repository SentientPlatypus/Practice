class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = nums[0]
        count = 0

        for i in range(0, len(nums)):
            n = nums[i]

            if count == 0:
                candidate = n

            if n == candidate:
                count += 1
            else:
                count -= 1
        
        return candidate
