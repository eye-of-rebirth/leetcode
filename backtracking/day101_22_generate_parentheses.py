# 22.括号生成 / 回溯 / medium
# 参考解法，待独立补做。


class Solution:
    def generateParenthesis(self, n):
        result = []
        path = []

        def backtrack(open_count, close_count):
            if close_count == n:
                result.append("".join(path))
                return

            if open_count < n:
                path.append("(")
                backtrack(open_count + 1, close_count)
                path.pop()

            # 只有还有未匹配的左括号时，才能加右括号。
            if close_count < open_count:
                path.append(")")
                backtrack(open_count, close_count + 1)
                path.pop()

        backtrack(0, 0)
        return result
