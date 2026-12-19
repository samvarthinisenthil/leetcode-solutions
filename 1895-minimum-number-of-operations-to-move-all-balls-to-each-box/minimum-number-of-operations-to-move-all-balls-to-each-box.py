class Solution:
    def minOperations(self, boxes: str) -> list[int]:
        ls=[]
        ones=[idx for idx, el in enumerate(boxes) if el=='1']
        for idx, box in enumerate(boxes):
            count=0 
            for el in ones:
                count+=abs(idx - el)
            ls.append(count)
        return ls