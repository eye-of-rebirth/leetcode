# 501.二叉搜索树中的众数 / 二叉树 / easy
# 参考解法，待独立补做。

class Solution:
    def findMode(self, root):
        stack = []
        node = root
        previous = None
        count = best = 0
        modes = []

        while node is not None or stack:
            while node is not None:
                stack.append(node)
                node = node.left

            node = stack.pop()
            # 中序遍历中，相同的值连续出现。
            count = count + 1 if node.val == previous else 1
            previous = node.val

            if count > best:
                best = count
                modes = [node.val]
            elif count == best:
                modes.append(node.val)

            node = node.right

        return modes
