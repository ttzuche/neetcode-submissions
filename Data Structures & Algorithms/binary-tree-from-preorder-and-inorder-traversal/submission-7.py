class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        positions = {v: i for i, v in enumerate(inorder)}
        pre_idx = 0

        def dfs(l, r): # l, r pointer for inorder.
            nonlocal pre_idx
            if l > r:
                return None

            root = TreeNode(preorder[pre_idx])
            pre_idx += 1  # 指向 preorder 中下一个待构建的节点
            mid = positions[root.val]

            root.left = dfs(l, mid-1)   # 先构建左子树
            root.right = dfs(mid+1, r)  # 再构建右子树
            return root

        return dfs(0, len(inorder)-1)