# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 112. Path Sum (Easy)
# Time Complexity: O(N) - trong trường hợp xấu nhất duyệt qua toàn bộ N nút của cây
# Space Complexity: O(H) - chiều cao của ngăn xếp đệ quy (O(log N) nếu cân bằng, O(N) nếu lệch)

class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if not root:
            return False

        # Nếu là nút lá, kiểm tra tổng còn lại có khớp với giá trị nút lá không
        if not root.left and not root.right:
            return root.val == targetSum

        remaining = targetSum - root.val
        return self.hasPathSum(root.left, remaining) or self.hasPathSum(root.right, remaining)

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: root = [5,4,8,11,null,13,4,7,2,null,null,null,1], targetSum = 22 -> True
    root1 = TreeNode(5,
                     TreeNode(4, TreeNode(11, TreeNode(7), TreeNode(2))),
                     TreeNode(8, TreeNode(13), TreeNode(4, None, TreeNode(1))))
    print(sol.hasPathSum(root1, 22))  # Output: True

    # Test Example 2: root = [1, 2, 3], targetSum = 5 -> False
    root2 = TreeNode(1, TreeNode(2), TreeNode(3))
    print(sol.hasPathSum(root2, 5))  # Output: False

    # Test Example 3: root = [], targetSum = 0 -> False
    print(sol.hasPathSum(None, 0))  # Output: False