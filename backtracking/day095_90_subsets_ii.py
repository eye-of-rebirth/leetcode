# 90.子集 II / 回溯 / medium
# 参考解法，待独立补做。


class Solution:
    def subsetsWithDup(self, nums):
        values = sorted(nums)
        result = []
        path = []

        def backtrack(start):
            result.append(path.copy())
            for index in range(start, len(values)):
                # 只跳过同一层的重复候选，下一层仍可选相同值。
                if index > start and values[index] == values[index - 1]:
                    continue
                path.append(values[index])
                backtrack(index + 1)
                path.pop()

        backtrack(0)
        return result
