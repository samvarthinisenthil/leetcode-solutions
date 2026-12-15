class Solution(object):
    def digitFrequencyScore(self, n):
        count=0
        for num in str(n):
            count+=int(num)
        return count
        