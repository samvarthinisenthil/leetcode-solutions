class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        st=set(nums)
        mx, mn=max(st), min(st)
        return [x for x in range(mn, mx + 1) if x not in st]