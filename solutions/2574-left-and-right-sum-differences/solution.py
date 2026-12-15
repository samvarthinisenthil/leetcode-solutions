class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        ans=[]
        left=0
        right=sum(nums)
        for num in nums:
            right-=num
            ans.append(abs(left-right))
            left+=num
        return ans