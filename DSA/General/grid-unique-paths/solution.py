class Solution:
    def uniquePaths(self, m, n):
        dp = [[-1] * n for _ in range(m)]

        def solve(i, j, dp):
            if dp[i][j] != -1: return dp[i][j]
            if i == 0 and j == 0: return 1

            if i < 0 or j < 0: return 0

            up = solve(i-1, j, dp)
            left = solve(i, j-1, dp)

            dp[i][j] = up + left

            return dp[i][j]

        return solve(m-1, n-1, dp)