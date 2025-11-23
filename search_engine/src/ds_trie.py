# src/ds_trie.py

class TrieNode:
    def __init__(self):
        self.childern = {}
        self.is_word = False
        self.posting = {}

class Index:
    ds_name = "Trie"
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self,keyword,url,count=1):
        node = self.root
        for ch in keyword:
            if ch  not in  node.childern:
                node.childern[ch] = TrieNode()
            node = node.childern[ch]
            
        node.is_word = True
        node.posting[url] = node.posting.get(url, 0) + count
    
    def search(self,keyword):
        node = self.root
        for ch in keyword:
            if ch not in node.childern:
                return []
            node = node.childern[ch]
        if not node.is_word:
            return []
        return  sorted(node.posting.items(), key=lambda x: x[1], reverse=True)
