class Solution:
    # def binary_search(self, low, high, arr, target):
    #     mid = (low + high )// 2
    #     if low > high:
    #         return False
    #     if arr[mid] == target:
    #         return True
    #     if target < arr[mid]:
    #         return self.binary_search(low, mid - 1, arr, target)
    #     if target > arr[mid]:
    #         return self.binary_search(mid+1, high, arr, target)

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # m = len(matrix)
        # n = len(matrix[0])
        # row = -1
        # low = 0
        # high = m - 1

        # while low <= high:
        #     mid = (low + high)//2
        #     if matrix[mid][0] == target:
        #         return True
            
        #     elif matrix[mid][0] < target:
        #         row = mid 
        #         low = mid + 1
        #     else :
        #         high = mid - 1

        # if row == -1:
        #     return False
        
        # return self.binary_search(0, n-1, matrix[row], target)
        m = len(matrix)
        n = len(matrix[0])

        l, r = 0, (m*n - 1)

        while l<=r:
            mid = (l + (r-l)//2)
            row, col = mid // n, mid % n
            if matrix[row][col] > target:
                r = mid - 1
            elif matrix[row][col] < target:
                l = mid + 1
            else :
                return True
        return False







        