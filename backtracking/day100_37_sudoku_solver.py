# 37.解数独 / 回溯 / hard
# 参考解法，待独立补做。


class Solution:
    def solveSudoku(self, board):
        digits = set("123456789")
        rows = [set() for _ in range(9)]
        columns = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty = []

        for row in range(9):
            for col in range(9):
                box = (row // 3) * 3 + col // 3
                value = board[row][col]
                if value == ".":
                    empty.append((row, col, box))
                else:
                    rows[row].add(value)
                    columns[col].add(value)
                    boxes[box].add(value)

        def backtrack(start):
            if start == len(empty):
                return True

            # 优先填候选最少的空格，遇到无候选的空格就立即回退。
            best_index = start
            best_candidates = digits
            for index in range(start, len(empty)):
                row, col, box = empty[index]
                candidates = digits - rows[row] - columns[col] - boxes[box]
                if not candidates:
                    return False
                if len(candidates) < len(best_candidates):
                    best_index = index
                    best_candidates = candidates

            empty[start], empty[best_index] = empty[best_index], empty[start]
            row, col, box = empty[start]
            for value in sorted(best_candidates):
                board[row][col] = value
                rows[row].add(value)
                columns[col].add(value)
                boxes[box].add(value)
                if backtrack(start + 1):
                    return True

                boxes[box].remove(value)
                columns[col].remove(value)
                rows[row].remove(value)
                board[row][col] = "."

            empty[start], empty[best_index] = empty[best_index], empty[start]
            return False

        backtrack(0)
