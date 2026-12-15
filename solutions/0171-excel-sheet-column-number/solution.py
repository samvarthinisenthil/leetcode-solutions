class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        res = 0
        for num in columnTitle:
            val=ord(num) - 64
            res=res*26 +val
        return res