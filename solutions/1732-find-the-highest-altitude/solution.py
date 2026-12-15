class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        altitude=0
        height=0
        for word in gain:
            altitude+=word
            if height < altitude:
                height=altitude
        return height