# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 113. Path Sum II (Medium)
# Time Complexity: O(N^2) trong trường hợp xấu nhất (cây cân bằng và mọi đường đi đều hợp lệ, mất O(N) để copy path)
# Space Complexity: O(H) cho ngăn xếp đệ quy và mảng path hiện tại (không tính mảng kết quả trả về)

class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        res = []
        path = []

        def dfs(node: TreeNode | None, remaining: int) -> None:
            if not node:
                return

            path.append(node.val)

            # Kiểm tra nếu là nút lá và tổng khớp với targetSum
            if not node.left and not node.right and node.val == remaining:
                res.append(list(path))
            else:
                dfs(node.left, remaining - node.val)
                dfs(node.right, remaining - node.val)

            # Quay lui (Backtrack)
            path.pop()

        dfs(root, targetSum)
        return res

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22
    root1 = TreeNode(5,
                     TreeNode(4, TreeNode(11, TreeNode(7), TreeNode(2))),
                     TreeNode(8, TreeNode(13), TreeNode(4, TreeNode(5), TreeNode(1))))
    print(sol.pathSum(root1, 22))  # Output: [[5, 4, 11, 2], [5, 8, 4, 5]]

    # Test Example 2: root = [1, 2, 3], targetSum = 5 -> []
    root2 = TreeNode(1, TreeNode(2), TreeNode(3))
    print(sol.pathSum(root2, 5))  # Output: []

    # Test Example 3: root = [1, 2], targetSum = 0 -> []
    print(sol.pathSum(TreeNode(1, TreeNode(2)), 0))  # Output: []