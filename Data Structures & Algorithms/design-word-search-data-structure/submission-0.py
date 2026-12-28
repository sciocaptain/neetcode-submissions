class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.endOfWord = True

    def search(self, word: str) -> bool:
        
        def dfs(idx, curr):
            if idx == len(word):
                return curr.endOfWord

            if word[idx] == '.':
                for child in curr.children.values():
                    if dfs(idx + 1, child):
                        return True
                return False
            
            if word[idx] in curr.children:
                return dfs(idx + 1, curr.children[word[idx]])

            return False

        return dfs(0, self.root)