class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        res=[]
        for i in nums:
            res.append(i%2)
        res.sort()
        return res