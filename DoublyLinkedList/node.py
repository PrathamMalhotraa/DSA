class Node:
    def __init__(self,value):
        self.value =  value
        self.next = None
        self.prev = None

class doublyLinkedList:

    def __init__(self,value):
        new_node = Node(value)
        self.head= new_node
        self.tail  = new_node
        self.length =1 
    
    def print_list(self):
        temp = self.head
        while temp != None:
            print(temp.value)
            temp =  temp.next
    
    def append(self,value):
        if self.head == None:
            new_node = Node(value)
            self.head= new_node
            self.tail  = new_node
            self.length =1
        
        else:
            new_node =  Node(value)
            self.tail.next  = new_node #update next of current tail node
            new_node.prev = self.tail # update prev of the new node
            self.tail  = new_node # update the tail of the node
            self.length+=1
        return True
    def pop(self):
        if self.head ==None:
            return None
        temp = self.tail
        if self.length ==1:
            self.head= None
            self.tail = None
            self.length=0
        else:
            self.tail = self.tail.prev
            self.tail.next= None
            temp.prev = None
            self.length-=1
        return temp
    
    def prepend(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head= new_node
            self.tail  = new_node
            self.length =1
        else:
            new_node.next = self.head #update the next of new node
            self.head.prev = new_node #update the prev of current head
            self.head = new_node #update the head
            self.length+=1
        return True
    def pop_first(self):
        if self.length==0:
            return None
        
        temp = self.head

        if self.length==1:
            self.head= None
            self.tail=None
            self.length=0
        else:
            self.head= self.head.next #updating the head
            self.head.prev = None #reoving prev link of new head
            temp.next= None #removing link of prev head
            self.length-=1
        return temp
    
    def get(self,index):
        if index<0 or index> self.length:
            return None
        mid_point = int(self.length/2)
        if index < mid_point:
            # print('in if')
            i=0
            temp = self.head
            while i< index:
                temp = temp.next
                i+=1
            return temp
        else:
            # print('in else')
            i = self.length-1
            temp = self.tail
            while i>index:
                temp = temp.prev
                i-=1
            return temp
    def set_val(self, index,value):
        if index<0 or index>self.length:
            return None
        
        mid_point = int(self.length/2)

        if index < mid_point:
            temp = self.head
            i=0
            while i< index:
                temp = temp.next
                i+=1
            temp.value = value
        else:
            temp = self.tail
            i= self.length-1
            while i > index:
                temp = temp.prev
                i-=1
            temp.value = value
        return True
    
    def insert(self, index,value):
        if index<0 or index>self.length:
            return None
        
        if index ==0:
            self.prepend(value=value)
            return True
        elif index == self.length-1:
            self.append(value)
            return True
        else:
            new_node = Node(value)
            mid_point = int(self.length/2)

            if index < mid_point:
                temp = self.head
                i=0
                while i< index:
                    temp = temp.next
                    i+=1
                new_node.prev = temp.prev
                new_node.next = temp
                #getting to the previous node of the temp to establish link
                temp_prev = temp.prev
                temp_prev.next = new_node # establishing link of prev of temp
                temp.prev =new_node # establishing the prev link of temp
                self.length+=1
            else:
                temp = self.tail
                i= self.length-1
                while i > index:
                    temp = temp.prev
                    i-=1
                new_node.prev = temp.prev
                new_node.next = temp
                #getting to the previous node of the temp to establish link
                temp_prev = temp.prev
                temp_prev.next = new_node # establishing link of prev of temp
                temp.prev =new_node # establishing the prev link of temp
                self.length+=1
            return True
    def remove(self,index):
        if index<0 or index>self.length:
            return None
        
        if index ==0:
            self.pop_first()
            return True
        elif index == self.length-1:
            self.pop()
            return True
        else:
            mid_point = int(self.length/2)

            if index < mid_point:
                temp = self.head
                i=0
                while i< index:
                    temp = temp.next
                    i+=1
                temp_prev =  temp.prev
                temp_prev.next = temp.next
                temp_next = temp.next
                temp_next.prev = temp.prev
                temp.prev = None
                temp.next= None
                self.length-=1
            else:
                temp = self.tail
                i= self.length-1
                while i > index:
                    temp = temp.prev
                    i-=1
                temp_prev =  temp.prev
                temp_prev.next = temp.next
                temp_next = temp.next
                temp_next.prev = temp.prev
                temp.prev = None
                temp.next= None
                self.length-=1
            return temp
    def is_pallindrom(self):
        temp1 = self.head
        temp2 = self.tail
        while temp1 != temp2:
            if temp1.value == temp2.value:
                temp1 = temp1.next
                temp2 =  temp2.prev
            else:
                return False
        
        return True
    
    def reverse(self):
        temp = self.head
        current =  self.head
        if self.head ==None:
            return 
        elif self.head.next == None:
            return
        else:
            temp_head = self.head
            self.head= self.tail
            self.tail= temp_head
            while temp is not None:
                temp =temp.next
                temp_add = current.prev
                current.prev = current.next
                current.next = temp_add
                current= temp
    
    def partition_list(self,x):
        d1 = Node('d1')
        d2 = Node('d2')
        d1_head = d1
        d2_head = d2
        d1_temp = d1_head
        d2_temp =d2_head
        temp = self.head
        while temp is not None:
            temp_add = temp
            temp = temp.next
            if temp_add.value < x:
                d1_temp.next= temp_add
                temp_add.prev = d1_temp
                temp_add.next = None
                d1_temp =d1_temp.next
            elif temp_add.value >= x:
                d2_temp.next= temp_add
                temp_add.prev = d2_temp
                temp_add.next = None
                d2_temp =d2_temp.next
        
        d1_temp.next  = d2_head.next

        d2_head.next.prev  = d1_temp

        self.head = d1_head.next
        self.tail = d2_temp

        d1_head.next= None
        d2_head.next= None

    def swap_pairs(self):
        if self.head == None:
            return
        elif self.head.next is None:
            return
        else:
            temp = self.head
            current_node = self.head
            next_node = self.head
            prev_node = self.head
            # self.head = self.head.next
            temp_head_store = self.head.next
            while temp is not None and temp.next is not None:
                # print(temp.value)
                if temp.next.next is not None:
                    temp = temp.next.next
                else:
                    temp =None

                # print(temp.value)
                if current_node == self.head:
                    next_node = current_node.next  #initialize next_node to current
                    current_node.next = temp
                    next_node.prev = current_node.prev
                    current_node.prev = next_node
                    next_node.next = current_node
                    temp.prev = current_node
                    current_node = temp
                
                elif temp == None:
                    prev_node = current_node.prev #initialize prev_node to current
                    next_node = current_node.next #initialize next_node to current
                    prev_node.next = next_node
                    current_node.prev = next_node
                    current_node.next = temp
                    next_node.prev = prev_node
                    next_node.next =current_node
                    current_node = temp
            
                else:
                    prev_node = current_node.prev #initialize prev_node to current
                    next_node = current_node.next #initialize next_node to current
                    prev_node.next = next_node
                    current_node.prev = next_node
                    current_node.next = temp
                    next_node.prev = prev_node
                    next_node.next =current_node
                    temp.prev =current_node
                    current_node = temp
            

            self.head = temp_head_store




        
           

#append to the linked list
my_dll=  doublyLinkedList(3)
my_dll.append(8)
my_dll.append(5)
my_dll.append(10)
my_dll.append(2)
my_dll.append(1)
my_dll.print_list()
# my_dll.partition_list(5)
my_dll.swap_pairs()
my_dll.print_list()


#pop the list 
# print(my_dll.pop().value)
# print(my_dll.pop().value)
# print(my_dll.pop())
# my_dll.print_list()

#prepend to the list
# my_dll.prepend(3)
# my_dll.print_list()

#pop_first
# print(my_dll.pop_first().value)
# my_dll.print_list()

#get value
# print(my_dll.get(0).value)
# print(my_dll.get(1).value)
# print(my_dll.get(2).value)

#set value of a node at index
# my_dll.set_val(0,1000)
# my_dll.set_val(2,5000)
# my_dll.print_list()

#insert the value 
# my_dll.insert(2,3000)
# my_dll.print_list()
# my_dll.insert(1,6000)
# my_dll.print_list()

#remove a value at index
# my_dll.print_list()
# my_dll.remove(2)
# my_dll.print_list()
