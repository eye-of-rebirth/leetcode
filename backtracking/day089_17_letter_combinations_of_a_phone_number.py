# 17.电话号码的字母组合 / 回溯 / medium
# 参考解法，待独立补做。


class Solution:
    def letterCombinations(self, digits):
        if not digits:
            return []

        keypad = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
        }
        result = []
        path = []

        def backtrack(index):
            if index == len(digits):
                result.append("".join(path))
                return

            for letter in keypad[digits[index]]:
                path.append(letter)
                backtrack(index + 1)
                path.pop()

        backtrack(0)
        return result
