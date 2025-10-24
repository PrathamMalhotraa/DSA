class Node:
    def __init__(self,value):
        self.value = value
        self.left= None
        self.right =None

class bst:
    def __init__(self):
        self.root  =None
    
    def insert(self,value):
        new_node = Node(value)
        if self.root ==None:
            self.root = new_node
            return True
        else:
            temp =self.root
            while True:
                if temp.value == new_node.value:
                    return False
                else:
                    #move left logic
                    if temp.value > new_node.value:
                        #check if the left place is empty
                        if temp.left is None: 
                            temp.left= new_node
                            return True
                        #if left position is occupied move left
                        elif temp.left is not None:
                            temp =temp.left
                    elif temp.value < new_node.value:
                        if temp.right is None:
                            temp.right =new_node
                            return True
                        elif temp.right is not None:
                            temp =temp.right
    def contains(self,value):
        if self.root  == None:
            return False
        temp = self.root
        while temp is not None:
            if temp.value == value:
                return temp
            else:
                if temp.value> value:
                    temp= temp.left
                elif temp.value< value:
                    temp=temp.right
        if temp==None:\
            return False
        
    def recursive_contains(self,node,value):
        #edge case if passed node in None that means node cannot be found 
        if node == None:
            return False
        elif node.value == value:
            # print(node.value)
            return True
        elif node.value > value:
            # print(node.value)
            return self.recursive_contains(node.left,value)
        elif node.value < value:
            # print(node.value)
            return self.recursive_contains(node.right,value)
    
    def _r_contains(self,value):

        return self.recursive_contains(self.root,value)
    
    def r__insert(self,node,new_node):
        if node == None:
            self.root = new_node
        elif new_node.value < node.value:
            if node.left is not None:
                self.r__insert(node.left,new_node)
            elif node.left is None:
                node.left = new_node
        elif new_node.value > node.value:
            if node.right is not None:
                self.r__insert(node.right,new_node)
            elif node.right is None:
                node.right = new_node

    def r__insert_logic_2(self,node,value):
        if node is None:
            return Node(value)
        elif node.value > value:
            node.left = self.r__insert_logic_2(node.left,value)
        elif node.value < value:
            node.right = self.r__insert_logic_2(node.right,value)
        return node

        
    def r_insert(self,value):
        # new_node = Node(value)
        # self.r__insert(self.root,new_node)
        if self.root is None:
            self.root = Node(value)
        self.r__insert_logic_2(self.root,value)
    




        

my_tree= bst()
my_tree.insert(2)
my_tree.insert(1)
my_tree.insert(3)
my_tree.r_insert(4)
my_tree.r_insert(7)
# print(my_tree.root.value)
# print(my_tree.root.left.value)
# print(my_tree.root.right.value)
print(my_tree._r_contains(4))
print(my_tree._r_contains(3))
print(my_tree._r_contains(7))