class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        s=sum(nums)
        d=0
        for i in nums:
            for j in str(i):
                d+=int(j)
        return abs(s-d)