class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        ROWS = len(matrix)
        COLS = len(matrix[0])
        res = []

        for c in range(COLS):
            curr = []
            for r in range(ROWS):
                curr.append(matrix[r][c])
            res.append(curr)

        return res
            