class Solution:
    def checkString(self, s: str) -> bool:
        return "ba" not in s          # a 'b' followed later by an 'a' always leaves an adjacent "ba" somewhere