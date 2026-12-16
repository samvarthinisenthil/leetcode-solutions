class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        ans =[]
        for i in sentences:
            words=len(i.split())
            ans.append(words)
        return max(ans)