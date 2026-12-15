class Solution:
    def twoOutOfThree(self, nums1: list[int], nums2: list[int], nums3: list[int]) -> list[int]:
        n1,n2,n3 = set(nums1),set(nums2),set(nums3)
        res = (n1 & n2) | (n2 & n3) | (n1 & n3)
        return list(res)