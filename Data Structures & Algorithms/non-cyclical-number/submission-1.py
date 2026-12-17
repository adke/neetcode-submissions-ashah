class Solution:
    def isHappy(self, n: int) -> bool:
        visit = set()

        def calcSquares(num):
            output = 0
            while num != 0:
                digit = num % 10
                output += (digit ** 2)
                num = num // 10
            return output
        
        curr = n
        while True:
            res = calcSquares(curr)
            if res == 1:
                return True
            elif res in visit:
                return False
            else:
                visit.add(res)
                curr = res

        
            
            