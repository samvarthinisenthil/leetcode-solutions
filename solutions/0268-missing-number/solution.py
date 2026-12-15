class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        for i in range(n+1):
            found=0
            for j in range(n):
                if nums[j]==i:
                    found=1
                    break
            if found==0:
                return i