class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        alp="abcdefghijklmnopqrstuvwxyz"
        rev=alp[::-1]
        ans=""
        for word in words:
            tol=0
            for ch in word:
                tol+=weights[alp.index(ch)]
            ans+=rev[tol%26]
        return ans