class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        ROWS = len(matrix)
        COLS = len(matrix[0])

        for r in range(ROWS):
            for c in range(r + 1, COLS):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]

        for r in range(ROWS):
            # can use two pointer technique for vertical reflection
            left = 0
            right = ROWS - 1

            while left < right:
                matrix[r][left], matrix[r][right] = matrix[r][right], matrix[r][left]
                left += 1
                right -= 1

        
