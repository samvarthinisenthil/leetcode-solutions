class Solution:
    def isStrictlyPalindromic(self, n: int) -> bool:
        for i in range(2, n - 1):
            num=n
            digits=[]
            while num>0:
                digits.append(num%i)
                num//=i
            if digits!=digits[::-1]:
                return False
        return True