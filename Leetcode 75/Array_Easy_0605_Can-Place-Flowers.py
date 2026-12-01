class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        final=0
        count=0
        length=len(flowerbed)-1
        if flowerbed[0]==0:
            count=1
        for i in range(length):

            if flowerbed[i]==flowerbed[i+1]:
                count+=1
            else:
                final+=int((count)/2)
                count=0
        if flowerbed[-1]==0:
            count+=1
            final+=int((count)/2)
        return (n<=final)