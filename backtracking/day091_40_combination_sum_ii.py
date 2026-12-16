# 40.组合总和 II / 回溯 / medium
# 参考解法，待独立补做。


class Solution:
    def combinationSum2(self, candidates, target):
        values = sorted(candidates)
        result = []
        path = []

        def backtrack(start, remaining):
            if remaining == 0:
                result.append(path.copy())
                return

            for index in range(start, len(values)):
                value = values[index]
                if value > remaining:
                    break
                # 只跳过同一层的重复值，保留路径中使用多个相同值的可能。
                if index > start and value == values[index - 1]:
                    continue

                path.append(value)
                backtrack(index + 1, remaining - value)
                path.pop()

        backtrack(0, target)
        return result
