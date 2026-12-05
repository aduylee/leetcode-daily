from typing import Optional

# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next

# 116. Populating Next Right Pointers in Each Node (Medium)
# Time Complexity: O(N) - mỗi nút trong cây được thăm đúng 1 lần
# Space Complexity: O(1) - chỉ sử dụng các con trỏ hằng số, không dùng hàng đợi hay đệ quy

class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
            return None

        leftmost = root

        # Vì là cây nhị phân hoàn hảo, nếu leftmost.left tồn tại thì tầng dưới chắc chắn có nút
        while leftmost.left:
            head = leftmost
            while head:
                # 1. Nối hai nút con cùng cha
                head.left.next = head.right

                # 2. Nối con phải của nút hiện tại với con trái của nút kế tiếp bên phải
                if head.next:
                    head.right.next = head.next.left

                head = head.next

            leftmost = leftmost.left

        return root

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    def serialize_with_next(root):
        res = []
        leftmost = root
        while leftmost:
            curr = leftmost
            while curr:
                res.append(curr.val)
                curr = curr.next
            res.append('#')
            leftmost = leftmost.left
        return res

    sol = Solution()

    # Test Example 1: root = [1, 2, 3, 4, 5, 6, 7]
    root1 = Node(1,
                 Node(2, Node(4), Node(5)),
                 Node(3, Node(6), Node(7)))
    sol.connect(root1)
    print(serialize_with_next(root1))  # Output: [1, '#', 2, 3, '#', 4, 5, 6, 7, '#']

    # Test Example 2: root = []
    print(serialize_with_next(sol.connect(None)))  # Output: []