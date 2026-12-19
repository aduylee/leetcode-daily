# 132. Palindrome Partitioning II (Hard)
# Time Complexity: O(N^2) - mở rộng tâm palindrome cho N vị trí
# Space Complexity: O(N) - mảng dp 1 chiều lưu số lần cắt tối thiểu

class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        if n <= 1:
            return 0

        dp = list(range(n))

        def expand(left: int, right: int) -> None:
            while left >= 0 and right < n and s[left] == s[right]:
                if left == 0:
                    dp[right] = 0
                else:
                    candidate = dp[left - 1] + 1
                    if candidate < dp[right]:
                        dp[right] = candidate
                left -= 1
                right += 1

        for i in range(n):
            expand(i, i)      # Palindrome độ dài lẻ
            expand(i, i + 1)  # Palindrome độ dài chẵn

        return dp[-1]

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: s = "aab" -> 1 (["aa", "b"])
    print(sol.minCut("aab"))  # Output: 1

    # Test Example 2: s = "a" -> 0
    print(sol.minCut("a"))    # Output: 0

    # Test Example 3: s = "ab" -> 1
    print(sol.minCut("ab"))   # Output: 1
