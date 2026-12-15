class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        total=sum(nums)
        left_sum=0
        min_diff= float('inf')
        res=0
        for i in range(n):
            left_sum= left_sum + nums[i]
            right_sum = total - left_sum
            left_avg = left_sum //(i+1)
            if i == n-1:
                right_avg=0
            else:
                right_avg = right_sum // (n - i - 1)
            dif = abs(left_avg - right_avg)
            if dif < min_diff:
                min_diff = dif
                result = i
        return result