class Solution:
    def climbStairs(self, n: int) -> int:
        if n<=2:
            return n
        # dp = [0] * (n+1)
        # dp[1] = 1
        # dp[2] = 2

        # for i in range(3, n+1):
        #     dp[i] = dp[i-1] + dp[i-2]
        
        # return dp[-1]


        prev1, prev2 = 1,2

        for _ in range(2, n):
            prev1, prev2 = prev2, prev1+prev2
        return prev2 
