class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        res=[]
        for num in arr2:
            for x in arr1:
                if num==x:
                    res.append(num)
        for x in sorted(arr1):
            if x not in arr2:
                res.append(x)
        return res