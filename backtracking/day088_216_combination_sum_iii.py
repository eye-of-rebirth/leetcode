# 216.组合总和 III / 回溯 / medium
# 参考解法，待独立补做。


class Solution:
    def combinationSum3(self, k, n):
        result = []
        path = []

        def backtrack(start, remaining):
            slots = k - len(path)
            if slots == 0:
                if remaining == 0:
                    result.append(path.copy())
                return

            # 数字按递增顺序选择，且要为后续位置留足候选。
            for value in range(start, 11 - slots):
                if value > remaining:
                    break
                path.append(value)
                backtrack(value + 1, remaining - value)
                path.pop()

        backtrack(1, n)
        return result
