class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        nums.sort()
        count = 0
        i = 0
        j = len(nums) - 1
        while i < j:
            temp = nums[i] + nums[j]
            if temp < k:
                i += 1
            elif temp > k:
                j -= 1
            else:
                count += 1
                i += 1
                j -= 1
        return count
