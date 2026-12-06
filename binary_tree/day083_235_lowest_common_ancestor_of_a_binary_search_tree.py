# 235.二叉搜索树的最近公共祖先 / 二叉树 / medium
# 参考解法，待独立补做。

class Solution:
    def lowestCommonAncestor(self, root, p, q):
        low, high = sorted((p.val, q.val))
        node = root

        while node is not None:
            if node.val < low:
                node = node.right
            elif node.val > high:
                node = node.left
            else:
                return node

        return None
