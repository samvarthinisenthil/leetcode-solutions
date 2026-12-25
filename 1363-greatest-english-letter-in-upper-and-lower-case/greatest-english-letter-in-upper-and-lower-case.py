class Solution:
    def greatestLetter(self, s: str) -> str:
        ans=""
        for i in s:
            if i.isupper() and i.lower() in s:
                ans=max(ans,i)
        return ans