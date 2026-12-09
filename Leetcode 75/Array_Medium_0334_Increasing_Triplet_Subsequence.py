class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        first = float('inf')
        second = float('inf')
        
        for num in nums:
            if num <= first:
                # Found a new smallest number for the start of a triplet
                first = num
            elif num <= second:
                # Found a number larger than 'first', update the middle of our triplet
                second = num
            else:
                # Found a number larger than both 'first' and 'second'
                return True
                
        return False