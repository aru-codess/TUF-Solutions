class Solution:
    def rotateArray(self, nums, k: int) -> None:
        # print(nums[k:] , nums[0:k])

        n = len(nums)
        k %= n

        nums[:] = nums[k:] + nums[0:k]