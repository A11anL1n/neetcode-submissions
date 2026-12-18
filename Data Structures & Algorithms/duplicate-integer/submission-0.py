class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dictionary = {}
        for number in nums:
            if number in dictionary:
                return True
            else:
                dictionary[number] = True
        return False