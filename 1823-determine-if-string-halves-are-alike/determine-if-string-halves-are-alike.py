class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        vowels="aeiouAUEIO"
        mid=len(s)//2
        a=b=0
        for i in s[:mid]:
            if i in vowels:
                a+=1
        for j in s[mid:]:
            if j in vowels:
                b+=1
        return a==b