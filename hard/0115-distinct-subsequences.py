# 115. Distinct Subsequences (Hard)
# Time Complexity: O(M * N) - với M = len(s), N = len(t)
# Space Complexity: O(N) - tối ưu mảng quy hoạch động xuống 1 chiều

class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m, n = len(s), len(t)
        if m < n:
            return 0

        dp = [0] * (n + 1)
        dp[0] = 1

        for i in range(m):
            # Duyệt ngược từ n về 1 để tránh ghi đè dữ liệu của bước i - 1
            for j in range(n, 0, -1):
                if s[i] == t[j - 1]:
                    dp[j] += dp[j - 1]

        return dp[n]

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: s = "rabbbit", t = "rabbit" -> 3
    print(sol.numDistinct("rabbbit", "rabbit"))  # Output: 3[cite: 16]

    # Test Example 2: s = "babgbag", t = "bag" -> 5
    print(sol.numDistinct("babgbag", "bag"))     # Output: 5[cite: 16]