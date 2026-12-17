# 131.分割回文串 / 回溯 / medium
# 参考解法，待独立补做。


class Solution:
    def partition(self, s):
        result = []
        path = []

        def backtrack(start):
            if start == len(s):
                result.append(path.copy())
                return

            for end in range(start + 1, len(s) + 1):
                piece = s[start:end]
                if piece != piece[::-1]:
                    continue

                path.append(piece)
                backtrack(end)
                path.pop()

        backtrack(0)
        return result
