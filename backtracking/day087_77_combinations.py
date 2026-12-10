# 77.组合 / 回溯 / medium
# 参考解法，待独立补做。


class Solution:
    def combine(self, n, k):
        result = []
        path = []

        def backtrack(start):
            remaining = k - len(path)
            if remaining == 0:
                result.append(path.copy())
                return

            # 选完当前数后，必须还剩足够的数填满路径。
            last_start = n - remaining + 1
            for value in range(start, last_start + 1):
                path.append(value)
                backtrack(value + 1)
                path.pop()

        backtrack(1)
        return result
