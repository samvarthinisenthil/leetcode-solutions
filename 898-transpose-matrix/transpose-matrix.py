class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        ans=[]
        for i in range(len(matrix[0])):
            row=[]
            for j in range(len(matrix)):
                row.append(matrix[j][i])
            ans.append(row)
        return ans