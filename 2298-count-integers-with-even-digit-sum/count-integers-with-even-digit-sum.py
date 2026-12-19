class Solution:
    def countEven(self, num: int) -> int:
        count=0
        for i in range(1,num+1):
            s=0
            for j in str(i):
                s+=int(j)
            if s%2==0:
                count+=1
        return count