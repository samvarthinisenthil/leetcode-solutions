class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        low=0
        high=len(s)
        result=[]
        for i in s:
            if i=='I':
                result.append(low)
                low+=1
            else:
                result.append(high)
                high-=1
        result.append(low)
        return result