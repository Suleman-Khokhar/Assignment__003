
##         Simple AVL Tree Py file           ## 

class AVLNode:
    def __init__(self,keyword= None,balance = 0,left=None,right = None,parent = None):
        self.keyword = keyword
        self.posting = {}
        self.balance = balance
        self.left = left
        self.right = right
        self.parent = parent
        

class Index:
    ds_name = "AVL Tree"
    def __init__(self,root=None):
        self.root = root
    
    def insert(self,keyword,url,count=1):        
        new_node = AVLNode(keyword)
        if self.root == None:
            self.root = new_node
            self.root.posting[url] = count
            return
        else:
            temp = self.root
            while(temp):
                if keyword == temp.keyword:
                    temp.posting[url] = temp.posting.get(url, 0) + count  
                    return
                elif keyword < temp.keyword:
                    #     # Left side   
                    if temp.left == None:
                            temp.left = new_node
                            temp.left.parent = temp
                            new_node.posting[url] = count
                            break
                    else:
                            temp = temp.left
                elif keyword > temp.keyword:
                        # Right side                 
                    if temp.right == None:
                            temp.right = new_node
                            temp.right.parent = temp
                            new_node.posting[url] = count
                            break
                    else:
                            temp = temp.right
                else:
                    break
            
            while temp is not None:
                balance = self.balancing_value(temp) 
                # Left heavy
                if balance < -1:
                    if self.balancing_value(temp.left) <= 0:
                        self.LL_Rotation(temp)
                    else:
                        self.LR_Rotation(temp)
                # Right heavy
                elif balance > 1:
                    if self.balancing_value(temp.right) >= 0:
                        self.RR_Rotation(temp)
                    else:
                        self.RL_Rotation(temp)
                temp = temp.parent
      
    def height_value(self,node = None):
        if node is None:
                return 0
        return 1 + max(self.height_value(node.left),self.height_value(node.right))
    
    
    def balancing_value(self,node = None):
        return  ( self.height_value(node.right) - self.height_value(node.left))
            
    
    def LL_Rotation(self,A = None):
        
        #      A                      B
        #     / \                   /   \
        #    B   T3     -->        T1    A
        #   / \                         / \
        #  T1  T2                      T2  T3
                                        

        B = A.left      # Al 
        T2 = B.right    # Br
        
        ## Perform roatation
        B.right = A
        A.left = T2
        
        ## updating parent
        if T2 :
            T2.parent = A 
        B.parent = A.parent
        A.parent = B
        
        ##  B is root if 
        if B.parent is None:
            self.root = B
        ## grand father referrence update 
        else:
            if B.parent.left == A:
                B.parent.left = B
            else:
                B.parent.right = B
                
                    
        
    def RR_Rotation(self,A=None):
#             A                              B
        #      \                            / \
        #       B           ---->          A   T3
        #      / \                        / \
        #    T2  T3                     T1  T2

        B = A.right      # Ar
        T2 = B.left      # Bl
        
        ##    Perform Rotation 
        B.left = A
        A.right = T2
         
        ## Updating parent
        if T2 :
            T2.parent = A
        B.parent = A.parent
        A.parent = B
        
        ## If B is root if 
        if B.parent is None:
            self.root = B
        ## grandfather exisst so update its referrence 
        else:
            if B.parent.right == A:
                B.parent.right = B
            else:    
                B.parent.left = B
        

    def LR_Rotation(self, A=None):
       
        #     A                       A                     C
        #    / \                     / \                  /   \
        #   B   T4     --> (RR) -->  C   T4    --> (LL)  B     A
        #  / \                     / \                  / \   / \
        # T1  C                   B  T3                T1 T2 T3 T4
        #     / \                /\
        #     T2 T3            T2 T3

        B = A.left
        C = B.right
        T2 = C.left
        T3 = C.right

        # Store original parent before any changes
        parent = A.parent

        # Step 1: Rotate left on B
        B.right = T2
        if T2:
            T2.parent = B
        C.left = B
        B.parent = C

        # Step 2: Rotate right on A
        A.left = T3
        if T3:
            T3.parent = A
        C.right = A
        A.parent = C

        # Step 3: Fix grandparent link
        C.parent = parent
        if parent is None:
            self.root = C
        else:
            if parent.left == A:
                parent.left = C
            else:
                parent.right = C


            
    def RL_Rotation(self, A=None):
        # """
        #     A                         A                        C
        #     / \                       / \                     /   \
        #   T1  B        --> (LL) -->  T1  C      --> (RR) --> A     B
        #      / \                       / \                 / \   / \
        #     C   T4                     T2  B              T1 T2 T3 T4
        #    / \                            / \
        #   T2 T3                          T3 T4
        # """

        B = A.right
        C = B.left
        T2 = C.left
        T3 = C.right

        # 🔹 Store original parent before any reassignments
        parent = A.parent

        # Step 1: Rotate right on B
        B.left = T3
        if T3:
            T3.parent = B
        C.right = B
        B.parent = C

        # Step 2: Rotate left on A
        A.right = T2
        if T2:
            T2.parent = A
        C.left = A
        A.parent = C

        # Step 3: Fix grandparent link
        C.parent = parent
        if parent is None:
            self.root = C
        else:
            if parent.right == A:
                parent.right = C
            else:
                parent.left = C


#   Delete node from the tree :
    def delete_node(self,node = None):
        find = self.search(node)
        if find is None:
            return False
        else:    
    ## _____________Cases__________________
        
        ## ______________ : 0 child case : ___________________
            parent_find = find.parent
            
            if find.left is None and find.right is None:
               if find is self.root :
                   self.root = None
                   self.root.parent = None
               elif find is parent_find.left:
                   parent_find.left = None
               else: #find is parent_find.right:
                   parent_find.right = None
               
               find.parent = None
               return True          
        
        ## ______________ : 1 child case :  ___________________
    
             # ______________________________________________________________________ #
            
            ## If No grandfather exist but right 1 child
             
                 ## Checking for Right side child only 
            
            elif find.left is None:
                child = find.right
                if find is self.root :
                    self.root = child
                    self.root.right = None
                    child.parent = None
                    self.root.parent = None
                    
                ## If grandfather exist but left 1 child 
            
                elif find is parent_find.left:
                    parent_find.left = child
                    child.parent = parent_find
 
                ## If grandfather exist but right 1 child 
                    
                else: # find is parent_find.right:
                    parent_find.right = child
                    child.parent = parent_find
                return True
                
                # ______________________________________________________________________ #
            
                ## If No grandfather exist but right 1 child

                     ## Checking for Right side child only 
            
            elif find.right is None:
                child = find.left
                if find is self.root :
                    self.root = child
                    self.root.left = None
                    child.parent = None
                    self.root.parent = None
                    
                ## If grandfather exist but left 1 child 
            
                elif find is parent_find.left:
                    parent_find.left = child
                    child.parent = parent_find
 
                ## If grandfather exist but right 1 child 
                    
                else: # find is parent_find.right:
                    parent_find.right = child
                    child.parent = parent_find
                return True
                    
        ## ______________ : 2 child case :  ___________________ ##
            
            elif find.left is not None and  find.right is not None:
                
                ### Finding the maximum value from the left sub tree 
                max_value = self.max_value(find.left)
                
                ## storing the parent of maximum value 
                max_vale_parent = max_value.parent
                
                ## Copying the max value in targeted node 
                find = max_value

                
                ## Storing the child of max_value if its left child exist 
                max_value_child = max_value.left
                
                ## Deleting the node maximum value referrence
                if max_value is max_vale_parent.left:
                    max_vale_parent.left = max_value_child
                
                else: # max_value is max_vale_parent.right
                    max_vale_parent.right = max_value_child
                
                if max_value_child is not None:
                    max_value_child.parent =  max_vale_parent
                    return True
            else:
                return False     
              
        while temp is not None:
            balance = self.balancing_value(temp) 
            # Left heavy
            if balance < -1:
                if self.balancing_value(temp.left) <= 0:
                    self.LL_Rotation(temp)
                else:
                    self.LR_Rotation(temp)
            # Right heavy
            elif balance > 1:
                if self.balancing_value(temp.right) >= 0:
                    self.RR_Rotation(temp)
                else:
                    self.RL_Rotation(temp)
            temp = temp.parent

                    
#   Maximum node value in left sub tree :
    def max_value(self,node = None):
        if node.right is None:
            return node
        return self.max_value(node.right)

#   Minimum node value in right sub tree :
    def min_value(self,node = None):
        if node.left is None:
            return node
        return self.min_value(node.left)


#   Searching the node 
    def search(self,keyword = None):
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
    # if you not want to print but want the lists of avl elements 
    # def inorderH(self, node, lists=None):
    #     if lists is None:
    #         lists = []
    #     if node is None:
    #         return lists
    #     self.inorderH(node.left, lists)
    #     lists.append(f"Key: {node.keyword}")
    #     self.inorderH(node.right, lists)
    #     return lists

    # def inorder(self):
    #     return self.inorderH(self.root)
                             
    
    def inorderH(self,node):
        if node is None:
            return 
        self.inorderH(node.left)
        print(f"Key: {node.keyword} ")
        self.inorderH(node.right)
    
    def inorder(self):
        self.inorderH(self.root)
        # ---------- 2. Preorder Traversal ----------
    def preorder(self, node):
        if node:
            print(node.keyword, end=" ")
            self.preorder(node.left)
            self.preorder(node.right)
    
    def postorder(self, node):
        if node:
            self.postorder(node.left)
            self.postorder(node.right)
            print(node.keyword, end=" ")

    # ---------- 4. Level Order (Breadth First) ----------
    def level_order(self, node):
        if node is None:
            return
        queue = [node]
        while queue:
            current = queue.pop(0)
            print(current.keyword, end=" ")
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)

    # ---------- 5. Print Tree Structure (Visual) ----------
    def print_tree(self, node, level=0, prefix="Root: "):
        """Prints the tree visually (rotated form)."""
        if node is not None:
            print(" " * (level * 5) + prefix + str(node.keyword) +
                  f" (BF={self.balancing_value(node)})")
            if node.left:
                self.print_tree(node.left, level + 1, "L--- ")
            if node.right:
                self.print_tree(node.right, level + 1, "R--- ")
    