class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allo={(old,new) for old,new in mappings}
        for start in range(len(s)-len(sub) + 1):
            for i, old in enumerate(sub):
                targ = s[start + i]
                if old != targ and (old,targ) not in allo:
                    break
            else:
                return True
        return False