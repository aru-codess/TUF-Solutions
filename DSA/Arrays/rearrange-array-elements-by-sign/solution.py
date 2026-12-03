class Solution:
    def rearrangeArray(self, nums):
        pos = []
        neg = []

        for it in nums:
            if it > 0: pos.append(it)
            else: neg.append(it)

        print(pos, neg)

        for idx, it in enumerate(pos):
            nums[2 * idx] = pos[idx]
            nums[2 * idx + 1] = neg[idx]

        return nums
