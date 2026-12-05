# 236.二叉树的最近公共祖先 / 二叉树 / medium
# 参考解法，待独立补做。

class Solution:
    def lowestCommonAncestor(self, root, p, q):
        parent = {root.val: None}
        stack = [root]

        # 题目保证节点值唯一，用值定位父节点。
        while p.val not in parent or q.val not in parent:
            node = stack.pop()
            for child in (node.left, node.right):
                if child is not None:
                    parent[child.val] = node
                    stack.append(child)

        ancestors = set()
        node = p
        while node is not None:
            ancestors.add(node.val)
            node = parent[node.val]

        node = q
        while node.val not in ancestors:
            node = parent[node.val]

        return node
