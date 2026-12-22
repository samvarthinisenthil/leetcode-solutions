class Solution:
    def sortSentence(self, s: str) -> str:
        word=s.split()
        ans=[""]*len(word)
        for i in word:
            ans[int(i[-1])-1]=i[:-1]
        return " ".join(ans)