class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {num: i for i, num in enumerate(nums)}
        for a, b in operations:
            i =pos[a]
            nums[i]=b
            del pos[a]
            pos[b]= i
        return nums