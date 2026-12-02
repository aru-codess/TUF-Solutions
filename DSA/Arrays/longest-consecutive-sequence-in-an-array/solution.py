class Solution:
    def longestConsecutive(self, nums):
        # Brute -> Pickin each element then Linear Search for next, TC -> O(N^3), SC -> O(1)
        # Better -> Sorting

        st = set(nums)
        count = ans = 0
        
        for it in st:
            count = 0
            if (it - 1) in st:
                continue

            while it in st:
                it += 1
                count += 1
            
            ans = max(ans, count)

        return ans
