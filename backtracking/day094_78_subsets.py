# 78.子集 / 回溯 / medium
# 参考解法，待独立补做。


class Solution:
    def subsets(self, nums):
        result = []
        path = []

        def backtrack(start):
            # 当前路径本身就是一个子集，包括初始的空路径。
            result.append(path.copy())
            for index in range(start, len(nums)):
                path.append(nums[index])
                backtrack(index + 1)
                path.pop()

        backtrack(0)
        return result
