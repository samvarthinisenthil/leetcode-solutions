class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"
        result=""
        hexa="0123456789abcdef"
        num = num & 0xffffffff
        while num:
            rem=num & 15
            result += hexa[rem]
            num = num >> 4
        return result[::-1]