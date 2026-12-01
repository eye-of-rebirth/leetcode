# 700.二叉搜索树中的搜索 / 二叉树 / easy
# 参考解法，待独立补做。

class Solution:
    def searchBST(self, root, val):
        node = root

        while node is not None:
            if val == node.val:
                return node
            if val < node.val:
                node = node.left
            else:
                node = node.right

        return None
