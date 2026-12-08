# 119. Pascal's Triangle II (Easy)
# Time Complexity: O(rowIndex^2) - tính lần lượt từ hàng 1 đến rowIndex
# Space Complexity: O(rowIndex) - chỉ sử dụng duy nhất mảng kết quả đầu ra

class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        row = [1] * (rowIndex + 1)

        for i in range(1, rowIndex + 1):
            # Duyệt ngược từ i - 1 về 1 để không ghi đè giá trị của hàng trước
            for j in range(i - 1, 0, -1):
                row[j] += row[j - 1]

        return row

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: rowIndex = 3 -> [1, 3, 3, 1]
    print(sol.getRow(3))  # Output: [1, 3, 3, 1]

    # Test Example 2: rowIndex = 0 -> [1]
    print(sol.getRow(0))  # Output: [1]

    # Test Example 3: rowIndex = 1 -> [1, 1]
    print(sol.getRow(1))  # Output: [1, 1]