class Solution:
    def longestConsecutive(self, nums):
        # Brute -> Pickin each element then Linear Search for next, TC -> O(N^3), SC -> O(1)
        # Better -> Sorting, TC -> O(NLogN) + O(N), SC -> O(LogN)

        # Optimal -> Using Set, TC -> O(N) + (2N), SC -> O(N)
        st = set(nums) # O(N)
        count = ans = 1
        
        for it in st: # O(N)
            count = 1
            if (it - 1) in st:
                continue

            while it + 1 in st: # O(N)
                it += 1
                count += 1
            
            ans = max(ans, count)

        return ans
