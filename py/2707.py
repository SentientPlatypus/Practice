class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        N = len(s)
        memo = {}
        trieRoot = TrieNode()

        #constructing the trie:
        for word in dictionary:
            cur = trieRoot
            for char in word:
                if char not in cur.children:
                    cur.children[char] = TrieNode()
                cur = cur.children[char]
            cur.endOfWord = True

        def M(i: int):
            if i in memo:
                return memo[i]

            if i == N:
                return 0
            
            skip = 1 + M(i + 1)
            startNewWord = float("inf")

            #traverse trie for possible words
            cur = trieRoot
            for j in range(i, N):
                if s[j] in cur.children:
                    cur = cur.children[s[j]]
                    if cur.endOfWord:
                        startNewWord = min(startNewWord, M(j + 1))
                else:
                    break

            res = min(skip, startNewWord)
            memo[i] = res
            return res
        
        return M(0)

    def minExtraCharNoTrie(self, s: str, dictionary: List[str]) -> int:
        N = len(s)
        memo = {}

        def M(i: int):
            if i in memo:
                return memo[i]

            if i == N:
                return 0
            
            skip = 1 + M(i + 1)
            startNewWord = float("inf")
            for j in range(i, N):
                if s[i: j + 1] in dictionary:
                    startNewWord = min(startNewWord, M(j + 1))
            
            res = min(skip, startNewWord)
            memo[i] = res
            return res
        
        return M(0)
