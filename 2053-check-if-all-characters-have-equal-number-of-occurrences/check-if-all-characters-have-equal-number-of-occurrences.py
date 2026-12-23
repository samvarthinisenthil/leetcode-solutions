class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        a=set()
        for i in set(s):
            a.add(s.count(i))
        return len(a)==1