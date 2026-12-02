class Solution:
    def perfectSum(self, arr, K):
        n = len(arr)
        dp = [[-1] * (K + 1) for _ in range(n)]

        def solve(idx, target, dp):
            # if target == 0 and arr[0] == 0: return 2
            if target == 0: return 1
            if idx == 0: return 1 if arr[0] == target else 0
            if dp[idx][target] != -1: return dp[idx][target]

            not_take = solve(idx-1, target, dp)
            take = False

            if arr[idx] <= target: 
                take = solve(idx-1, target - arr[idx], dp)

            dp[idx][target] = take + not_take
            return dp[idx][target]

        return int(solve(n - 1, K, dp) % (10**9 + 7))