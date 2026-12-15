class Solution:
    def countOdds(self, low: int, high: int) -> int:
        count = (high-low)//2
        if high%2 or low%2:
            count+=1
        return count