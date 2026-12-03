class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        x,y=len(str1),len(str2)
        if str1+str2!=str2+str1:
            return ""
        else:
            while y!=0:
                x,y=y,x%y
            return str1[:x]