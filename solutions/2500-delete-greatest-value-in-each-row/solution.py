class Solution:
    def deleteGreatestValue(self, grid: list[list[int]]) -> int:
        for row in grid:
            row.sort()
        total = 0
        for col in range(len(grid[0])):
            maximum = 0
            for row in grid:
                maximum = max(maximum, row.pop())
            total += maximum
        return total