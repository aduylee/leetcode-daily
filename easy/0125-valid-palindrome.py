# 125. Valid Palindrome (Easy)
# Time Complexity: O(N) - mỗi ký tự được kiểm tra tối đa 1 lần bởi mỗi con trỏ
# Space Complexity: O(1) - so sánh trực tiếp tại chỗ, không cấp phát chuỗi phụ

class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: s = "A man, a plan, a canal: Panama" -> True
    print(sol.isPalindrome("A man, a plan, a canal: Panama"))  # Output: True

    # Test Example 2: s = "race a car" -> False
    print(sol.isPalindrome("race a car"))  # Output: False

    # Test Example 3: s = " " -> True
    print(sol.isPalindrome(" "))  # Output: True
