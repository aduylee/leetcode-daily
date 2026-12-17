from collections import deque

# 130. Surrounded Regions (Medium)
# Time Complexity: O(M * N) - mỗi ô trên lưới M x N được thăm tối đa vài lần hằng số
# Space Complexity: O(M * N) - hàng đợi BFS trong trường hợp xấu nhất toàn bộ lưới là 'O'

class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        if not board or not board[0]:
            return

        rows, cols = len(board), len(board[0])
        queue = deque()

        # Thu thập tất cả các ô 'O' nằm trên đường biên
        for r in range(rows):
            for c in (0, cols - 1):
                if board[r][c] == "O":
                    board[r][c] = "#"
                    queue.append((r, c))

        for c in range(cols):
            for r in (0, rows - 1):
                if board[r][c] == "O":
                    board[r][c] = "#"
                    queue.append((r, c))

        # BFS đánh dấu mọi ô 'O' liên thông với biên thành '#'
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        while queue:
            r, c = queue.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                    board[nr][nc] = "#"
                    queue.append((nr, nc))

        # Chuyển các ô 'O' bị bao vây thành 'X' và trả '#' về 'O'
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "#":
                    board[r][c] = "O"

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1
    board1 = [
        ["X", "X", "X", "X"],
        ["X", "O", "O", "X"],
        ["X", "X", "O", "X"],
        ["X", "O", "X", "X"],
    ]
    sol.solve(board1)
    for row in board1:
        print(row)
    # Output:
    # ['X', 'X', 'X', 'X']
    # ['X', 'X', 'X', 'X']
    # ['X', 'X', 'X', 'X']
    # ['X', 'O', 'X', 'X']

    # Test Example 2: board = [["X"]]
    board2 = [["X"]]
    sol.solve(board2)
    print(board2)  # Output: [['X']]
