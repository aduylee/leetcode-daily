from collections import defaultdict, deque

# 126. Word Ladder II (Hard)
# Time Complexity: O(N * L * 26 + Ans * L) - BFS tìm tầng ngắn nhất + DFS truy vết ngược từ endWord
# Space Complexity: O(N * L)

class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:
        word_set = set(wordList)
        if endWord not in word_set:
            return []

        word_set.add(beginWord)
        dist: dict[str, int] = {beginWord: 0}
        queue = deque([beginWord])
        found_depth = -1

        while queue:
            curr = queue.popleft()
            curr_depth = dist[curr]

            if found_depth != -1 and curr_depth >= found_depth:
                break

            for i in range(len(curr)):
                prefix, suffix = curr[:i], curr[i + 1:]
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    if ch == curr[i]:
                        continue
                    nxt = prefix + ch + suffix
                    if nxt in word_set and nxt not in dist:
                        dist[nxt] = curr_depth + 1
                        if nxt == endWord:
                            found_depth = curr_depth + 1
                        queue.append(nxt)

        if endWord not in dist:
            return []

        # Xây danh sách các từ kế tiếp hợp lệ ở đúng tầng tiếp theo (dist[nxt] == dist[curr] + 1)
        # hoặc truy vết ngược từ endWord về beginWord
        res: list[list[str]] = []
        path: list[str] = [endWord]

        def backtrack(word: str) -> None:
            if word == beginWord:
                res.append(path[::-1])
                return

            target_depth = dist[word] - 1
            for i in range(len(word)):
                prefix, suffix = word[:i], word[i + 1:]
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    if ch == word[i]:
                        continue
                    prev = prefix + ch + suffix
                    if dist.get(prev) == target_depth:
                        path.append(prev)
                        backtrack(prev)
                        path.pop()

        backtrack(endWord)
        return res

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()
    words1 = ["hot", "dot", "dog", "lot", "log", "cog"]
    print(sol.findLadders("hit", "cog", words1))
    # Output: [['hit', 'hot', 'dot', 'dog', 'cog'], ['hit', 'hot', 'lot', 'log', 'cog']]
