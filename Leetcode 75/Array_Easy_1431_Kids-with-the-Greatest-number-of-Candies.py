class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        result=[]
        maxCandy=max(candies)
        for i in candies:
            new=i+extraCandies
            if new>=maxCandy:
                result.append(True)
            else:
                result.append(False)
        return result