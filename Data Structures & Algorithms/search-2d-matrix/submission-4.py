class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        new_list = []
        left = 0
        for row in matrix:
            for num in row:
                new_list.append(num)
        right = len(new_list) - 1
        while left <= right:
            mid = (left + right)//2
            if target < new_list[mid]:
                right = mid - 1
            elif target > new_list[mid]:
                left = mid + 1
            elif target == new_list[mid]:
                return True
        return False 
        
