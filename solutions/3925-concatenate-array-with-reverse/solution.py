class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        res=nums[::-1]
        return nums+res