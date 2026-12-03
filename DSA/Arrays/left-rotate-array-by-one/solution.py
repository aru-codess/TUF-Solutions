class Solution:
    def rotateArrayByOne(self, nums):
        n = len(nums)
        firstItm = nums[0]

        i = 1
        while i < n:
            nums[i-1] = nums[i]
            i += 1

        nums[n-1] = firstItm