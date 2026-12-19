class Solution:
    def countDigits(self, num: int) -> int:
        count=0
        for nums in str(num):
            if num % int(nums) == 0:
                count+=1
        return count