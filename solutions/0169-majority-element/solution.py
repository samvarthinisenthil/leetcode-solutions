class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candiate = None
        count=0
        for num in nums:
            if count==0:
                candiate=num
            if candiate == num:
                count +=1
            else:
                count -=1
        return candiate