class Solution:
    def knapsack01(self, wt, val, n, W):
        n = len(wt)
        dp = [[-1] * (W + 1) for _ in range(n)]

        def solve(idx, curr_w_capacity, dp):
            if idx == 0:
                return val[0] if curr_w_capacity >= wt[0] else 0
            
            if dp[idx][curr_w_capacity] != -1: return dp[idx][curr_w_capacity]

            take = -1e9

            if curr_w_capacity >= wt[idx]: 
                take = val[idx] + solve(idx - 1, curr_w_capacity - wt[idx], dp)

            notTake = 0 + solve(idx - 1, curr_w_capacity, dp)
            
            dp[idx][curr_w_capacity] = max(take, notTake)
            return dp[idx][curr_w_capacity]
        
        return solve(n - 1, W, dp)