class Solution:
    def equalPartition(self, n, arr):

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

        totalSum = sum(arr)
        if totalSum % 2 == 1: return False

        dp = [[-1] * (totalSum + 1) for _ in range(n)]

        return solve(n-1, totalSum//2, dp)