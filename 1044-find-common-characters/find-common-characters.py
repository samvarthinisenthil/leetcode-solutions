class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        ans=[]
        for i in set(words[0]):
            count=min(word.count(i) for word in words)
            ans+=[i]*count
        return ans