class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        morse = [".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..",
                 ".---", "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.",
                 "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."]
        result=set()
        for word in words:
            code=""
            for ch in word:
                code+= morse[ord(ch)-ord('a')]
            result.add(code)
        return len(result)