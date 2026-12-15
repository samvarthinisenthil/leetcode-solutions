class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        ans=0
        for i in nums:
            ans=ans | i
        return ans *(2**(len(nums)-1))