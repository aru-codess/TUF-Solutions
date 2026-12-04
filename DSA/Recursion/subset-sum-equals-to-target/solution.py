class Solution:
    def isSubsetSum(self, arr, target):
        n = len(arr)
        dp = [[-1] * (target + 1) for _ in range(n)]

        def solve(idx, target, dp):
            if target == 0: return True
            if idx == 0: return arr[0] == target
            if dp[idx][target] != -1: return dp[idx][target]

            not_take = solve(idx-1, target, dp)
            take = False

            if arr[idx] <= target: 
                take = solve(idx-1, target - arr[idx], dp)

            dp[idx][target] = take or not_take
            return dp[idx][target]

        # return solve(n - 1, target, dp)
        def solve_tabu(arr, target):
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
            
            return dp[n-1][target]

        return solve_tabu(arr, target)


    