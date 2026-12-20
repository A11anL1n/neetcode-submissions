class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1 #Start at the end 

        while l < r:
            #If bigger than target decrease r
            if numbers[l] + numbers[r] > target: 
                r -= 1
            # If less than target increase l
            elif numbers[l] + numbers[r] < target:
                l += 1
            else: #numbers equal our target
                return [l + 1, r + 1]
            


        
