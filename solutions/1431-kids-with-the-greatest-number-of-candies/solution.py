class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        res=[]
        greatest=max(candies)
        for i in candies:
            if i+extraCandies >= greatest:
                res.append(True)
            else:
                res.append(False)
        return res