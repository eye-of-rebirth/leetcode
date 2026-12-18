# 93.复原 IP 地址 / 回溯 / medium
# 参考解法，待独立补做。


class Solution:
    def restoreIpAddresses(self, s):
        result = []
        parts = []

        def backtrack(start):
            slots = 4 - len(parts)
            remaining = len(s) - start
            if not slots <= remaining <= 3 * slots:
                return
            if slots == 0:
                result.append(".".join(parts))
                return

            for end in range(start + 1, min(start + 3, len(s)) + 1):
                part = s[start:end]
                if len(part) > 1 and part[0] == "0":
                    break
                if int(part) > 255:
                    break

                parts.append(part)
                backtrack(end)
                parts.pop()

        backtrack(0)
        return result
