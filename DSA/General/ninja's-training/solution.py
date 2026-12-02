class Solution:
    def ninjaTraining(self, matrix):
        def solve(idx, last_activity):

            if idx == 0:
                maxi = 0
                for i in range(3):
                    if i != last_activity: 
                        maxi = max(maxi, matrix[0][i])
                return maxi

            opt1 = opt2 = opt3 = 0
            
            if last_activity != 0: opt1 = matrix[idx][0] + solve(idx-1, 0)
            if last_activity != 1: opt1 = matrix[idx][1] + solve(idx-1, 1)
            if last_activity != 2: opt1 = matrix[idx][2] + solve(idx-1, 2)

            return max(opt1, opt2, opt3)

        

        n = len(matrix)
        return solve(n-1, 3)


