class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        ans=[]
        word=s1.split()+s2.split()
        for i in word:
            if word.count(i)==1:
                ans.append(i)
        return ans            