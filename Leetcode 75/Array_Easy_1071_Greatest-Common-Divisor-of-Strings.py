class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        y=len(str1)
        x=len(str2)
        new=""
        if str1+str2!=str2+str1:
            return ""
        while y:
            x,y=y,x%y
        return str1[:x]