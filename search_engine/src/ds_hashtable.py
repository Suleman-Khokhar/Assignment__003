# src/ds_hashtable.py

class Index:
    ds_name = "Hash Table"
    def __init__(self):
            self.table = {}
            
    def insert(self,keyword,url,count = 1):
        if keyword not in self.table:
            self.table[keyword] = {}
            
        if url in self.table[keyword]:
            self.table[keyword][url]+=count
        else:
            self.table[keyword][url] = count
        
    def search(self, keyword):
        if keyword not in self.table:
            return []
        return sorted(self.table[keyword].items(), key=lambda x: x[1], reverse=True)
