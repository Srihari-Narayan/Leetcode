class Solution:
    def reverseWords(self, s: str) -> str:
        s2=s.split()
        s3=""
        for i in range(len(s2)-1,-1,-1):
            s3+=s2[i]+" "
        return s3.rstrip()