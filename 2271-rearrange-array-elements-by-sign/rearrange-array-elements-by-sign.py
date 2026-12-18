class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        poss=0
        neg=1
        res=[0]*len(nums)
        for i in nums:
            if i>0:
                res[poss]=i
                poss+=2
            else:
                res[neg]=i
                neg+=2
        return res