class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        ans=0
        for word in words:
            for i in word:
                if word.count(i)>chars.count(i):
                    break
            else:
                ans+=len(word)
        return ans