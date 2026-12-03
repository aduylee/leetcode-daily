# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 114. Flatten Binary Tree to Linked List (Medium)
# Time Complexity: O(N) - mỗi cạnh của cây được đi qua tối đa 2 lần
# Space Complexity: O(1) - biến đổi trực tiếp trên cây (in-place), không tốn ngăn xếp đệ quy

class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        curr = root
        while curr:
            if curr.left:
                # Tìm nút phải nhất của cây con bên trái
                runner = curr.left
                while runner.right:
                    runner = runner.right

                # Nối cây con bên phải hiện tại vào sau nút phải nhất đó
                runner.right = curr.right

                # Chuyển cây con bên trái sang bên phải và xóa con trỏ trái
                curr.right = curr.left
                curr.left = None

            curr = curr.right

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    def print_flattened(root):
        res = []
        while root:
            res.append(root.val)
            assert root.left is None, "Left pointer must be None"
            root = root.right
        return res

    sol = Solution()

    # Test Example 1: root = [1, 2, 5, 3, 4, null, 6] -> [1, 2, 3, 4, 5, 6]
    root1 = TreeNode(1,
                     TreeNode(2, TreeNode(3), TreeNode(4)),
                     TreeNode(5, None, TreeNode(6)))
    sol.flatten(root1)
    print(print_flattened(root1))  # Output: [1, 2, 3, 4, 5, 6]

    # Test Example 2: root = [] -> []
    root2 = None
    sol.flatten(root2)
    print(print_flattened(root2))  # Output: []

    # Test Example 3: root = [0] -> [0]
    root3 = TreeNode(0)
    sol.flatten(root3)
    print(print_flattened(root3))  # Output: [0]