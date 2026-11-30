# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 109. Convert Sorted List to Binary Search Tree (Medium)
# Time Complexity: O(N log N) - mỗi tầng đệ quy mất O(N) để tìm điểm giữa, có log N tầng
# Space Complexity: O(log N) - độ sâu tối đa của ngăn xếp đệ quy

class Solution:
    def sortedListToBST(self, head: ListNode | None) -> TreeNode | None:
        if not head:
            return None
        if not head.next:
            return TreeNode(head.val)

        # Tìm nút giữa bằng kỹ thuật con trỏ nhanh/chậm
        prev = None
        slow = head
        fast = head

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        # Ngắt liên kết giữa nửa trái và nút giữa
        if prev:
            prev.next = None

        root = TreeNode(slow.val)
        root.left = self.sortedListToBST(head)
        root.right = self.sortedListToBST(slow.next)

        return root

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    from collections import deque

    def build_linked_list(arr):
        dummy = ListNode(0)
        curr = dummy
        for val in arr:
            curr.next = ListNode(val)
            curr = curr.next
        return dummy.next

    def level_order(root):
        if not root:
            return []
        res, q = [], deque([root])
        while q:
            node = q.popleft()
            if node:
                res.append(node.val)
                q.append(node.left)
                q.append(node.right)
            else:
                res.append(None)
        while res and res[-1] is None:
            res.pop()
        return res

    sol = Solution()

    # Test Example 1: head = [-10, -3, 0, 5, 9]
    head1 = build_linked_list([-10, -3, 0, 5, 9])
    tree1 = sol.sortedListToBST(head1)
    print(level_order(tree1))  # Output: [0, -3, 9, -10, None, 5][cite: 13]

    # Test Example 2: head = []
    tree2 = sol.sortedListToBST(None)
    print(level_order(tree2))  # Output: [][cite: 13]