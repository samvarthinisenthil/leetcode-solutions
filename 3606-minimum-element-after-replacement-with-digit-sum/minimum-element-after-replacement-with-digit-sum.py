class Solution:
    def minElement(self, nums: List[int]) -> int:
        ans=[]
        for n in nums:
            s=0
            for digit in str(n):
                s+=int(digit)
            ans.append(s)
        return min(ans)