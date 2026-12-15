class Solution:
    def shortestToChar(self, s: str, c: str) -> list[int]:
        result=[]
        for i in range(len(s)):
            dis=len(s)
            for j in range(len(s)):
                if s[j]==c:
                    d=abs(i-j)
                    if d<dis:
                        dis=d
            result.append(dis)
        return result