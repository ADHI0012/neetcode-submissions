from collections import defaultdict
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        
        hashMap = defaultdict(list)
        wordList.append(beginWord)

        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1:]
                hashMap[pattern].append(word)
        
        visited = set()
        q = deque([beginWord])
        visited.add(beginWord)
        level = 1

        while q:
            size = len(q)
            for _ in range(size):
                node = q.popleft()
                if node == endWord:
                    return level
                for i in range(len(node)):
                    pattern = node[:i] + "*" + node[i + 1:]
                    for nei in hashMap[pattern]:
                        if nei not in visited:
                            visited.add(nei)
                            q.append(nei)
            level += 1

        return 0 

