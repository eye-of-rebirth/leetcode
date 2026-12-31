# 53.最大子数组和 / 贪心 / medium
# 参考解法，待独立补做。


class Solution:
    def maxSubArray(self, nums):
        ending_here = best = nums[0]

        for index in range(1, len(nums)):
            value = nums[index]
            # 之前的和为负时，直接从当前元素开始收益更高。
            ending_here = max(value, ending_here + value)
            best = max(best, ending_here)

        return best
