# 47.全排列 II / 回溯 / medium
# 参考解法，待独立补做。


class Solution:
    def permuteUnique(self, nums):
        values = sorted(nums)
        result = []
        path = []
        used = [False] * len(values)

        def backtrack():
            if len(path) == len(values):
                result.append(path.copy())
                return

            for index, value in enumerate(values):
                if used[index]:
                    continue
                # 相同值按下标顺序使用。前一个已在路径中时，可以继续选当前值。
                if index > 0 and value == values[index - 1] and not used[index - 1]:
                    continue

                used[index] = True
                path.append(value)
                backtrack()
                path.pop()
                used[index] = False

        backtrack()
        return result
