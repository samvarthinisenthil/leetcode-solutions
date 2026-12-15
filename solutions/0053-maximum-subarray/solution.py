class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maximum=nums[0]
        current=nums[0]
        for i in nums[1:]:
            current=max(i,current+i)
            maximum=max(current,maximum)
        return maximum