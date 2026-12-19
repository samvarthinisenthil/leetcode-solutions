class Solution:
    def countEven(self, num: int) -> int:
        temp=num
        s=0
        while temp>0:
            s+=temp%10
            temp=temp//10
        if s%2==0:
            return num//2
        else:
            return (num-1)//2