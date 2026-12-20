class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0
        for i in range(len(nums)):
            maxi=mini=nums[i]
            for j in range(i,len(nums)):
                maxi=max(maxi,nums[j])
                mini=min(mini,nums[j])
                ans+=maxi-mini
        return ans 