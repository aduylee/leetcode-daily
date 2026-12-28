# Definition for singly-linked list.
class ListNode:
    def __init__(self, x: int):
        self.val = x
        self.next = None

# 141. Linked List Cycle (Easy)
# Time Complexity: O(N) - duyệt tối đa tuyến tính qua danh sách
# Space Complexity: O(1) - chỉ dùng hai con trỏ slow và fast

class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True

        return False

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: [3, 2, 0, -4], pos = 1 -> True
    n0, n1, n2, n3 = ListNode(3), ListNode(2), ListNode(0), ListNode(-4)
    n0.next, n1.next, n2.next, n3.next = n1, n2, n3, n1
    print(sol.hasCycle(n0))  # Output: True

    # Test Example 2: [1, 2], pos = 0 -> True
    m0, m1 = ListNode(1), ListNode(2)
    m0.next, m1.next = m1, m0
    print(sol.hasCycle(m0))  # Output: True

    # Test Example 3: [1], pos = -1 -> False
    single = ListNode(1)
    print(sol.hasCycle(single))  # Output: False
