# 51.N 皇后 / 回溯 / hard
# 参考解法，待独立补做。


class Solution:
    def solveNQueens(self, n):
        result = []
        path = []
        columns = set()
        differences = set()
        sums = set()
        row_patterns = ["." * col + "Q" + "." * (n - col - 1) for col in range(n)]

        def backtrack(row):
            if row == n:
                result.append([row_patterns[col] for col in path])
                return

            for col in range(n):
                # 两个斜线方向分别用行列之差与行列之和标识。
                difference = row - col
                total = row + col
                if col in columns or difference in differences or total in sums:
                    continue

                path.append(col)
                columns.add(col)
                differences.add(difference)
                sums.add(total)
                backtrack(row + 1)
                sums.remove(total)
                differences.remove(difference)
                columns.remove(col)
                path.pop()

        backtrack(0)
        return result
