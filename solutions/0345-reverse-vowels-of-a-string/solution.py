class Solution:
    def reverseVowels(self, s: str) -> str:
        found = []
        vowel = 'aeiouAEIOU'
        for i in s:
            if i in vowel:
                found.append(i)
        res=[]
        for i in s:
            if i in vowel:
                res.append(found.pop())
            else:
                res.append(i)
        return "".join(res)