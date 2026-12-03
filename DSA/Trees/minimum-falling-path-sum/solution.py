class Solution:
    def minFallingPathSum(self, matrix):
        n = len(matrix)
        m = len(matrix[0])


        def solve(matrix, i, j, dp):

            if j < 0 or j >= m:
                return 1e9

            if i == 0:
                return matrix[0][j]

            if dp[i][j] != -1: return dp[i][j]

            up_left = matrix[i][j] + solve(matrix, i-1, j-1, dp)
            up = matrix[i][j] + solve(matrix, i-1, j, dp)
            up_right = matrix[i][j] + solve(matrix, i-1, j+1, dp)

            dp[i][j] = min(up_left, up, up_right)

            return dp[i][j]

        mini = 1e9
        dp = [[-1] * m for _ in range(n)]
        for j in range(m):
            mini = min(mini, solve(matrix, n-1, j, dp))

        return mini

        
