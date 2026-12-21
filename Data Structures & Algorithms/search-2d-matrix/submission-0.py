class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])

        top, bot = 0, ROWS - 1 
        while top <= bot:
            mr = (top + bot) // 2
            if target > matrix[mr][-1]:
                top = mr + 1
            elif target < matrix[mr][0]: 
                bot = mr - 1
            else:
                break
        
        if not (top <= bot): 
            return False
        
        mr = (top + bot) // 2
        l, r = 0, COLS - 1
        while l <= r: 
            m = (l + r) // 2
            if target > matrix[mr][m]:
                l = m + 1
            elif target < matrix[mr][m]: 
                r = m - 1 
            else:
                return True
        return False

