class Solution:
    def balancedStringSplit(self, s: str) -> int:
        count=0
        result=0
        for n in s:
            if n == 'R':
                count+=1
            else:
                count -=1
            if count == 0:
                result +=1
        return result