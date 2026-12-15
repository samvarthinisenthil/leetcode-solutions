class Solution:
    def reverseWords(self, s: str) -> str:
        s=s.split()
        res=[]
        for num in s:
            res.append(num[::-1])
        return " ".join(res)