# 118. Pascal's Triangle (Easy)
# Time Complexity: O(numRows^2) - tổng số phần tử cần tính là numRows * (numRows + 1) / 2
# Space Complexity: O(1) - không tính mảng kết quả đầu ra

class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        res = []

        for i in range(numRows):
            row = [1] * (i + 1)
            for j in range(1, i):
                row[j] = res[i - 1][j - 1] + res[i - 1][j]
            res.append(row)

        return res

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: numRows = 5 -> [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    print(sol.generate(5))  # Output: [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]

    # Test Example 2: numRows = 1 -> [[1]]
    print(sol.generate(1))  # Output: [[1]]