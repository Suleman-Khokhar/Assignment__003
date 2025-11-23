# src/ds_linkedlist.py

class LLNode:
    def __init__(self,url,count=0,next_node=None):
        self.url = url 
        self.count = count 
        self.next = next_node
    
class Index:
    ds_name = "Linked List"
    
    def __init__(self):
        
        self.map = {}
    
    # insert to the head_______
    def insert(self,keyword,url,count = 1):
        # _search the keyword from the dic_
        head = self.map.get(keyword)
        temp = head
        while temp:
            if temp.url == url:
                temp.count+=1
                self.map[keyword] = head
                return
            temp = temp.next
        new_node = LLNode(url,count,head)
        self.map[keyword] = new_node
    
    # search the url __
    def search(self,keyword):
        head = self.map.get(keyword)
        temp = head
        result = []
        while temp:
            result.append((temp.url,temp.count))
            temp = temp.next
        result.sort(key=lambda x: x[1], reverse=True)
        return result            