class Solution:
    def ninjaTraining(self, matrix):
        dp = [[-1] * 4 for _ in range(len(matrix))]

        def solve(idx, last_activity, dp):

            if idx == 0:
                maxi = 0
                for i in range(3):
                    if i != last_activity: 
                        maxi = max(maxi, matrix[0][i])
                return maxi

            if dp[idx][last_activity] != -1:
                return dp[idx][last_activity]

            opt1 = opt2 = opt3 = 0
            
            if last_activity != 0: opt1 = matrix[idx][0] + solve(idx-1, 0, dp)
            if last_activity != 1: opt2 = matrix[idx][1] + solve(idx-1, 1, dp)
            if last_activity != 2: opt3 = matrix[idx][2] + solve(idx-1, 2, dp)

            dp[idx][last_activity] = max(opt1, opt2, opt3)

            return dp[idx][last_activity]

        

        n = len(matrix)
        return solve(n-1, 3, dp)


