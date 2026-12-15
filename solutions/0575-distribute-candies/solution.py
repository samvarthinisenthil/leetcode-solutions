class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        type =len(set(candyType))
        return min(type,len(candyType)//2)