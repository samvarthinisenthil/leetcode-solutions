class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count={}
        for num in arr:
            if num in count:
                count[num]+=1
            else:
                count[num]=1
        return len(count.values()) == len(set(count.values()))