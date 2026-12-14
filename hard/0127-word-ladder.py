# 127. Word Ladder (Hard)
# Time Complexity: O(N * L * 26) - với N là số từ trong wordList, L là độ dài từ
# Space Complexity: O(N * L) - lưu tập từ và các frontier BFS

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        word_set = set(wordList)
        if endWord not in word_set:
            return 0

        front = {beginWord}
        back = {endWord}
        steps = 1

        while front and back:
            if len(front) > len(back):
                front, back = back, front

            next_front = set()
            for word in front:
                for i in range(len(word)):
                    prefix, suffix = word[:i], word[i + 1:]
                    for ch in "abcdefghijklmnopqrstuvwxyz":
                        if ch == word[i]:
                            continue
                        nxt = prefix + ch + suffix
                        if nxt in back:
                            return steps + 1
                        if nxt in word_set:
                            next_front.add(nxt)
                            word_set.remove(nxt)

            front = next_front
            steps += 1

        return 0

# --- TEST TRONG VS CODE ---
if __name__ == "__main__":
    sol = Solution()

    # Test Example 1: "hit" -> "cog" -> 5
    words1 = ["hot", "dot", "dog", "lot", "log", "cog"]
    print(sol.ladderLength("hit", "cog", words1))  # Output: 5

    # Test Example 2: "cog" không có trong wordList -> 0
    words2 = ["hot", "dot", "dog", "lot", "log"]
    print(sol.ladderLength("hit", "cog", words2))  # Output: 0
