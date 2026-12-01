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

        return solve(n - 1, target, dp)

    