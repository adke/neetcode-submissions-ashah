class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastIndex = {}

        for i, c in enumerate(s):
            lastIndex[c] = i

        end = 0
        currSize = 0
        res = []

        for i, c in enumerate(s):
            currSize += 1
            end = max(end, lastIndex[c])

            if i == end:
                res.append(currSize)
                currSize = 0
                end = 0
        return res
        