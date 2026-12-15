class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        result=[]
        sorted_score=sorted(score,reverse=True)
        for x in score:
            rank=sorted_score.index(x)+1
            if rank==1:
                result.append("Gold Medal")
            elif rank==2:
                result.append("Silver Medal")
            elif rank==3:
                result.append("Bronze Medal")
            else:
                result.append(str(rank))
        return result