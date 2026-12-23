class Solution:
    def minimumDifference(self, nums: list[int], k: int) -> int:
        nums.sort()
        ans=float('inf')
        for i in range(len(nums)-k+1):
            dif=nums[i+k-1]-nums[i]
            ans=min(ans, dif)
        return ans