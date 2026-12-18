class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        begin = 0
        for number in range(0, len(nums)):
            find_this = target - nums[number]
            for number2 in range(number + 1, len(nums)):
                if nums[number2] == find_this:
                    return [number, number2]
                else:
                    continue
