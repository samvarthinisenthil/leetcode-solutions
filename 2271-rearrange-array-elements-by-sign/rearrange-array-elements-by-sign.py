class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        poss=[]
        neg=[]
        res=[]
        for i in nums:
            if i > 0:
                poss.append(i)
            else:
                neg.append(i)
        for i in range(len(nums)//2):
            res.append(poss[i])
            res.append(neg[i])
        return res