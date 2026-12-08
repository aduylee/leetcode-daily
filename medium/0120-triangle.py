# 120. Triangle (Medium)
# Time Complexity: O(N^2) - duyệt qua tất cả các phần tử trong tam giác có N hàng
# Space Complexity: O(N) - chỉ sử dụng mảng 1 chiều có độ dài bằng hàng đáy

class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        dp = triangle[-1][:]

        for row in range(len(triangle) - 2, -1, -1):
            for i in range(len(triangle[row])):
                dp[i] = triangle[row][i] + min(dp[i], dp[i + 1])

        return dp[0]

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: triangle = [[2],[3,4],[6,5,7],[4,1,8,3]] -> 11 (2 + 3 + 5 + 1)
    triangle1 = [[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]
    print(sol.minimumTotal(triangle1))  # Output: 11

    # Test Example 2: triangle = [[-10]] -> -10
    triangle2 = [[-10]]
    print(sol.minimumTotal(triangle2))  # Output: -10