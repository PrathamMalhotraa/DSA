class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self,value):
        new_node = Node(value)
        self.head  = new_node
        self.tail = new_node
        self.length = 1
    
    def print_list(self):
        
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next

    
    def append_node(self,value):

        new_node = Node(value)
        if self.head == None:
            self.head= new_node
            self.tail = new_node
        else:
            #updating the tail nodes next add
            self.tail.next = new_node
            # updating the tail node
            self.tail = new_node
            #updating the length of the list
        self.length = self.length+1
        return True

    def pop_node(self):
        temp = self.head
        return_temp = self.tail
        #edge case 1 no node in the list
        if self.head is None:
            print('empty list')
            return None
        
        #edge case 2 only one node
        elif self.head ==  self.tail:
            self.head =None
            self.tail = None
            self.length=0
            
        #traverse till one node before tail
        else:
            while temp.next != self.tail:
                temp = temp.next
            
            self.tail = temp
            temp.next = None
            
            self.length-=1
        return return_temp

    def prepend_node(self,value):
        new_node = Node(value)

        if self.head ==None:
            self.head = new_node
            self.tail = new_node
            self.length +=1
        else:
            new_node.next  = self.head
            self.head= new_node
            self.length +=1
        return True
    
    def pop_first(self):
        temp = self.head
        if self.head ==None:
            print('empty list')
            return None
        elif self.head  == self.tail:
            self.head= None
            self.tail = None
            self.length=0
        else:
            self.head = self.head.next
            self.length-=1
        return temp
    
    def get(self, index):
        temp= self.head
        if index > self.length or index<0:
            print('Index out of range error')
            return None
        else:
            i=0
            while i<index:
                temp= temp.next
                i+=1
            return temp

    def set_value(self,index,value):
        if index>self.length-1 or index<0:
            print('error index out of range')
            return None
        else:
            temp = self.head
            i=0
            while i<index:
                temp = temp.next
                i+=1
            temp.value = value
            return temp      

    def insert(self, index,value):
        if index>self.length-1 or index<0:
            print('error index out of range')
            return False
        #if inserting at the begining
        elif index ==0:
            return self.prepend_node(value)
        #if inserting at the end
        elif index == self.length:
            return self.append_node(value)
        
        #insertion at the middle of LL
        else:
            temp  = self.head
            new_node = Node(value)
            i=0
            while i< index-1:
                temp =  temp.next
                i+=1
            new_node.next  = temp.next
            temp.next  = new_node
            self.length+=1
            return True
    
    def remove(self, index):
        if index>self.length-1 or index<0:
            print('error index out of range')
            return False
        #if inserting at the begining
        elif index ==0:
            return self.pop_first
        #if inserting at the end
        elif index == self.length-1:
            return self.pop_node()
        else:
            i=0
            temp = self.head
            pre=self.head
            while i==index-1:
                pre= temp
                temp = temp.next
                i+=1
            pre.next = temp.next
            self.length-=1
            return temp
    def reverse_ll(self):

        forward = self.head
        previous =  self.head
        temp = self.head

        while forward is not None:
            if forward == previous:
                forward = forward.next 
                previous.next = None
            else:

                temp = previous
                previous = forward
                forward = forward.next
                previous.next = temp
        temp= self.head
        self.head= self.tail
        self.tail=temp
    
    def find_middle_node(self):
        slow = self.head
        fast = self.head

        while fast.next is not None and fast.next.next is not None:
            slow =  slow.next
            fast =fast.next.next
        return slow
    def has_loop(self):
        if self.head== None:
            return False
        elif self.head.next ==None:
            return False
        else:
            slow =self.head
            fast=self.head
            while fast.next is not None and fast.next.next is not None:
                slow =  slow.next
                fast =fast.next.next
                if slow == fast:
                    return True
            return False
    def kth_element(self,k):

        if k==1:
            return self.tail
        else:
            slow = self.head
            fast = self.head.next
            step_size_decrease =1
            step_size =k
            while fast.next is not None:
                step_size = k - step_size_decrease 
                temp =step_size
                while temp>0 :
                    if fast.next is None:
                        return slow
                    fast =fast.next
                    temp-=1
                slow = slow.next
            return slow
    def remove_node(self,index):
        i=0
        temp=self.head
        prev=temp
        while i<index:
            prev=temp
            temp =temp.next
            i+=1
        prev.next =temp.next
        temp.next=None
    def test_remove_duplicates(self):
        positon = 0
        if self.head is None:
            return True
        else:
            temp = self.head
            numbers= set()
            while temp is not None:
                if temp.value not in numbers: #condtition to check if node is not duplicate
                    numbers.add(temp.value)
                    positon+=1
                else:
                    self.remove(positon)

                temp = temp.next
    
    def partition_list(self,value):
        dummy_node1= Node('d1')
        dummy_node2= Node('d2')
        next_dummy_node_1 = dummy_node1
        next_dummy_node_2 =dummy_node2

        temp = self.head
        #update head to point to dummynode1
        self.head = dummy_node1
        head_dummy_node2 = dummy_node2
        while temp is not None:
            current_node =temp
            temp =temp.next
            #add all values less than value parameter to dummynode1 list
            if current_node.value < value:
                next_dummy_node_1.next = current_node
                next_dummy_node_1 = current_node
                current_node.next =None
            elif current_node.value >= value:
                next_dummy_node_2.next = current_node
                next_dummy_node_2 = current_node
                current_node.next=None
        
        next_dummy_node_1.next = head_dummy_node2.next
        head_dummy_node2.next = None
        self.head  = dummy_node1.next
        dummy_node1.next =None
    
    def reverse_sub_ll(self,head):
        prev =head
        current =head
        forward =head
        tail = head
        while forward is not None:
            forward = forward.next
            if prev ==current:
                current.next = None
                current = forward
            else:
                current.next = prev
                prev =current
                current =forward
            if forward is not None and forward.next is None :
                head =forward
        return head, tail




    def reverse_between(self,start_index,end_index):
        start_prev =self.head
        end_next = self.head
        temp =self.head
        reverse_head = self.head
        return_head =None
        return_tail=None
        i=0
        while temp is not None and i<end_index+2:
            # print('i= ',i)
            if i == start_index-1:
                start_prev =temp
            elif i== end_index+1:
                end_next = temp
            elif i== start_index:
                reverse_head = temp
            elif i== end_index:
                last = temp
                temp =temp.next
                i+=1
                last.next = None
                return_head,return_tail = self.reverse_sub_ll(reverse_head)
                continue
            temp =temp.next
            i+=1
        start_prev.next = return_head
        return_tail.next = end_next

    def swap_pairs(self):
        temp = self.head
        temp_next = self.head
        prev = self.head
        if self.head is None: 
            return None
        if self.head.next is None:
            return True
        self.head = temp_next.next
        while temp_next is not None and temp is not None:
            # print('temp=' ,temp.value)

            if temp == temp_next and temp_next.next is not None:
                temp_next = temp.next
                temp_add = temp_next.next
                temp_next.next = temp
                temp.next = temp_add
                prev = temp
                temp = temp.next

            elif temp_next is not None:
                temp_next = temp.next
                if temp_next is not None:
                    temp_add = temp_next.next
                    temp_next.next = temp
                    temp.next = temp_add
                    prev.next = temp_next
                    prev = temp
                    temp = temp.next


            





my_ll = LinkedList(0)
my_ll.append_node(1)
my_ll.append_node(2)
my_ll.append_node(3)
my_ll.append_node(4)
# my_ll.print_list()
my_ll.append_node(5)
my_ll.swap_pairs()
my_ll.print_list()
# my_ll.partition_list(5)
# my_ll.reverse_between(1,3)
# my_ll.print_list()
# print(my_ll.head.value)
# print(my_ll.head.next.value)
# print(my_ll.head.next.next.value)
# print(my_ll.head.next.next.next.value)
# print(my_ll.head.next.next.next.next.value)
                

                






        


            
            

                

    

     
# #create a new LL
# my_ll = LinkedList(4) #0

# #append the node to LL
# my_ll.append_node(5) #1
# my_ll.append_node(6)#2
# my_ll.append_node(7)#3
# my_ll.append_node(8)#4
# my_ll.append_node(9)#5

# print(my_ll.find_middle_node().value)
# # my_ll.print_list()

#pop  a node

# return_node = my_ll.pop_node()
# return_node = my_ll.pop_node()
# return_node = my_ll.pop_node()
# print(return_node.value)
# my_ll.print_list()
# print(my_ll.head.next.value)

#prepend a node at begining
# my_ll.prepend_node(3)
# my_ll.print_list()

#pop first element 
# print(my_ll.pop_first().value)
# print(my_ll.pop_first().value)
# print(my_ll.pop_first().value)
# my_ll.print_list()


# get a value at a index
# print(my_ll.get(0).value)

#set a value at a index
# print(my_ll.set_value(1,100).value)


#insert a node in middle
# my_ll.insert(1,2000)
# my_ll.print_list()

# # #remove a node from middle
# my_ll.remove(2)
# my_ll.print_list()
# my_ll.reverse_ll()
# my_ll.print_list()

