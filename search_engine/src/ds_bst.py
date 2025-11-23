# src/ds_bst.py

class BSTNode:
    def __init__(self,keyword):
        self.keyword = keyword
        self.posting = {}  # url -> counting ----
        self.left = None
        self.right = None
        
class Index:
    ds_name = "Binary Search Tree"
    def __init__(self):
        self.root = None
    
    # inserting     
    def insert(self,keyword,url,count=1):
        node = BSTNode(keyword)
        temp = self.root
        if temp  is None:
            self.root = node
            self.root.posting[url] = count
            return
        while temp:
            if keyword == temp.keyword:
                temp.posting[url] = temp.posting.get(url, 0) + count  
                return
            elif keyword<temp.keyword:
                if temp.left == None:
                    temp.left = node
                    node.posting[url] = count
                    return
                else:
                    temp = temp.left
            elif keyword>temp.keyword:
                if temp.right == None:
                    temp.right = node
                    node.posting[url] = count
                    return
                else:
                    temp = temp.right
        return
                                
    # Search the keyword 
    
    def search(self,keyword):
        temp = self.root
        if temp  is None:
            return None
        while temp:
            if keyword == temp.keyword:
                return sorted(temp.posting.items(), key=lambda x: x[1], reverse=True)
            elif keyword < temp.keyword:
                temp = temp.left
            else:
                temp = temp.right

                                    
            
        