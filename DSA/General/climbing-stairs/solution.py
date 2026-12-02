class Solution:
    def climbStairs(self, n):
        dp = [-1] * (n+1)

        def solve(n, dp):
            if n == 0: return 1
            if n < 0: return 0

            if dp[n] != -1: return dp[n]

            one = solve(n-1, dp)
            two = solve(n-2, dp)

            dp[n] = one + two

            return dp[n] 

        # def solve_tabu():

            
        
        return solve(n, dp)
