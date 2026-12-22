# 491.非递减子序列 / 回溯 / medium
# 参考解法，待独立补做。


class Solution:
    def findSubsequences(self, nums):
        result = []
        path = []

        def backtrack(start):
            if len(path) >= 2:
                result.append(path.copy())

            used = set()
            for index in range(start, len(nums)):
                value = nums[index]
                if value in used or (path and value < path[-1]):
                    continue

                # 保留原数组顺序，只在本层跳过已选过的值。
                used.add(value)
                path.append(value)
                backtrack(index + 1)
                path.pop()

        backtrack(0)
        return result
