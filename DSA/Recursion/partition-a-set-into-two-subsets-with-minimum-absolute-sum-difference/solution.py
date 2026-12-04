class Solution:
    def minDifference(self, arr, n):

        def solve_tabu_dp_14(arr, target):
            n = len(arr)
            dp = [[False] * (target + 1) for _ in range(n)]

            for i in range(n): dp[i][0] = True
            if arr[0] <= target: dp[0][arr[0]] = True

            for i in range(1, n):
                for j in range(1, target+1):

                    not_take = dp[i-1][j]
                    take = False

                    if arr[i] <= j: 
                        take = dp[i-1][j - arr[i]]

                    dp[i][j] = take or not_take
            
            return dp[n-1]

        totSum = sum(arr)

        ans = solve_tabu_dp_14(arr, totSum//2)

        mini = 1e9

        for s1 in range(totSum//2 + 1):
            if ans[s1] == True:
                s2 = totSum - s1
                mini = min(mini, abs(s1 - s2))

        return mini
        

