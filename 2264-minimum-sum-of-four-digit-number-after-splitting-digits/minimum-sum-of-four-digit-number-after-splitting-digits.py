class Solution:
    def minimumSum(self, num: int) -> int:
        nums=sorted(str(num))
        n1=int(nums[0]+nums[2])
        n2=int(nums[1]+nums[3])
        return n1+n2