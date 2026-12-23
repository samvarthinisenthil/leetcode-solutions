class Solution:
    def countAsterisks(self, s: str) -> int:
        inside=False
        count=0
        for i in s:
            if i=='|':
                inside=not inside
            elif i=='*' and inside==False:
                count+=1
        return count