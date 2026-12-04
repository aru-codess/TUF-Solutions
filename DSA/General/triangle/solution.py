class Solution:
    def minTriangleSum(self, triangle):
        n = len(triangle)
        m = len(triangle[n-1])


        def solve(matrix, i, j, dp):

            if j < 0 or j > i:
                return 1e9

            if i == 0:
                return matrix[0][0]

            if dp[i][j] != -1: return dp[i][j]

            up_left = triangle[i][j] + solve(triangle, i-1, j-1, dp)
            up = triangle[i][j] + solve(triangle, i-1, j, dp)

            dp[i][j] = min(up_left, up)

            return dp[i][j]

        mini = 1e9
        dp = [[-1] * m for _ in range(n)]
        for j in range(m):
            mini = min(mini, solve(triangle, n-1, j, dp))

        return mini