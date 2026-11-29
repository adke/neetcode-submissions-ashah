class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        currMax, currMin = 1, 1

        for n in nums:
            if n == 0:
                # dont do anything but reset
                currMax = 1
                currMin = 1
                res = max(res, n)
                continue
            else:
                temp = currMax
                currMax = max(currMax * n, currMin * n, n)
                currMin = min(temp * n, currMin * n, n)

            res = max(res, currMax)

        return res