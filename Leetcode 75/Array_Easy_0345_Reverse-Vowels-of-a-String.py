class Solution:
    def reverseVowels(self, s: str) -> str:
        lenS=len(s)
        vowels=['a','e','i','o','u','A','E','I','O','U']
        new=[]
        s2=list(s)
        for i in s:
            if i in vowels:
                new.append(i)
        for i in range(lenS):
            if s2[i] in vowels:
                s2[i]=new[-1]
                new.pop()
        return "".join(s2)