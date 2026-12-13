from collections import defaultdict
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        def differByOne(a, b):
            if len(a) != len(b):
                return False
            
            diffs = 0
            
            for i in range(len(a)):
                if a[i] != b[i]:
                    diffs += 1
            
            return diffs == 1
        
        def bfs(source):
            q = collections.deque([source])
            visited = set()
            level = 1

            while q:
                size = len(q)
                for _ in range(size):
                    node = q.popleft()
                    print(node)
                    if node == endWord:
                        return level

                    for nei in hashMap[node]:
                        if nei not in visited:
                            q.append(nei)
                            visited.add(nei)
                level += 1
            return 0
        
        hashMap = defaultdict(list)
        wordList.append(beginWord)

        for i in range(len(wordList)):
            for j in range(len(wordList)):
                if i == j: continue
                if differByOne(wordList[i], wordList[j]):
                    hashMap[wordList[i]].append(wordList[j])
        return bfs(beginWord)

