class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        ans =0
        for i in sentences:
            words=len(i.split())
            ans=max(ans,words)
        return ans