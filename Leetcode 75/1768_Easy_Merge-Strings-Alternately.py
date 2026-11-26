class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        new=""
        
        if len(word1)>len(word2):
            maxWord=word1
            minL=len(word2)
        else:
            maxWord=word2
            minL=len(word1)

        for i in range(minL):
            new=new+word1[i]+word2[i]
        new+=maxWord[i+1:]
        return new
       