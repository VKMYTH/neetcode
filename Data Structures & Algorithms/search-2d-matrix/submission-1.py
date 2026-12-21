class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            if self.searchRow(row, target) == True:
                return True
            else:
                continue
        return False
    



    def searchRow(self, row: List[int], target: int) -> bool:
        low, high = 0, len(row)-1

        while low <= high:
            mid = low + (high - low) // 2
            if target > row[mid]:
                low = mid + 1
            elif target < row[mid]:
                high = mid - 1
            else:
                return True
        return False