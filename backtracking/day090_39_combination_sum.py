# 39.组合总和 / 回溯 / medium
# 参考解法，待独立补做。


class Solution:
    def combinationSum(self, candidates, target):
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
                path.append(value)
                # 下一层仍从当前索引开始，允许重复选同一个数。
                backtrack(index, remaining - value)
                path.pop()

        backtrack(0, target)
        return result
