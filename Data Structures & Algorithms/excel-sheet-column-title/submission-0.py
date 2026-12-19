class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res = []

        while columnNumber > 0:
            columnNumber -= 1
            offset = columnNumber % 26
            res.append(chr(ord("A") + offset))
            columnNumber = columnNumber // 26

        res.reverse()
        return "".join(res)