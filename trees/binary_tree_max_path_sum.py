
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        self.maximum = float('-inf')

        def dfs(node):
            if not node:
                return 0

            # Get maximum gain from left and right
            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))

            # Maximum path passing through current node
            current_sum = node.val + left + right

            # Update global maximum
            self.maximum = max(self.maximum, current_sum)

            # Return maximum one-sided gain to parent
            return node.val + max(left, right)

        dfs(root)

        return self.maximum
