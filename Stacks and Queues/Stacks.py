class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class Stack:
    def __init__(self,value):
        new_node = Node(value)
        self.top = new_node
        self.height = 1
    
    def print_stack(self):
        temp = self.top
        while temp is not None:
            print(temp.value)
            temp = temp.next
    def push(self,value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node
        self.height+=1
    
    def pop(self):
        if self.height == 0:
            return None
        else:
            temp = self.top
            self.top = self.top.next
            temp.next= None
            self.height-=1
            return temp

def sort_stack(s1):
    s2= []
    if len(s1)== 0:
        return None
    if len(s1) ==1:
        return s1
    while len(s1) != 0:
        temp = s1.pop()
        if len(s2) ==0:
            # print('in if block')
            s2.append(temp)
        elif temp > s2[-1]:
            # print('in elif 1 block')
            s2.append(temp)
        elif s2[-1] > temp:
            # print('in elif2 block')
            # print(s2[-1])
            while len(s2)>0 and s2[-1] > temp:
                # print(s2)
                # print(s2.pop())
                s1.append(s2.pop())
            s2.append(temp)
    while len(s2) != 0:
        s1.append(s2.pop())
    return s1
s1 = [5,4,3,2,1]
sort_stack(s1)
        


# my_stack = Stack(4)
# #push element to a stack
# my_stack.push(5)
# my_stack.push(6)
# my_stack.print_stack()
#pop element from a stack
# print(my_stack.pop().value)
# my_stack.pop()
# my_stack.print_stack()




# stack implementation using arrays
# class Stack:
#     def __init__(self):
#         self.stack_list = []

#     def print_stack(self):
#         for i in range(len(self.stack_list)-1, -1, -1):
#             print(self.stack_list[i])

#     def is_empty(self):
#         return len(self.stack_list) == 0

#     def peek(self):
#         if self.is_empty():
#             return None
#         else:
#             return self.stack_list[-1]

#     def size(self):
#         return len(self.stack_list)

#     def push(self, value):
#         self.stack_list.append(value)

#     def pop(self):
#         if self.is_empty():
#             return None
#         else:
#             return self.stack_list.pop()




# ##### WRITE SORT_STACK FUNCTION HERE #####
# #                                        #
# #  This is a separate function that is   #
# #  not a method within the Stack class.  #
# #                                        #
# #  <- INDENT ALL THE WAY TO THE LEFT <-  #
# #                                        #
# ##########################################
# def sort_stack(s1):
#     s2= Stack()
#     if len(s1.stack_list)== 0:
#         return None
#     if len(s1.stack_list) ==1:
#         return s1.stack_list
#     while len(s1.stack_list) != 0:
#         temp = s1.stack_list.pop()
#         if len(s2.stack_list) ==0:
#             # print('in if block')
#             s2.stack_list.append(temp)
#         elif temp > s2.stack_list[-1]:
#             # print('in elif 1 block')
#             s2.stack_list.append(temp)
#         elif s2.stack_list[-1] > temp:
#             # print('in elif2 block')
#             # print(s2[-1])
#             while len(s2.stack_list)>0 and s2.stack_list[-1] > temp:
#                 # print(s2)
#                 # print(s2.pop())
#                 s1.stack_list.append(s2.stack_list.pop())
#             s2.stack_list.append(temp)
#     while len(s2.stack_list) != 0:
#         s1.stack_list.append(s2.stack_list.pop())
#     return s1



# my_stack = Stack()
# my_stack.push(3)
# my_stack.push(1)
# my_stack.push(5)
# my_stack.push(4)
# my_stack.push(2)

# print("Stack before sort_stack():")
# my_stack.print_stack()

# sort_stack(my_stack)

# print("\nStack after sort_stack:")
# my_stack.print_stack()



# """
#     EXPECTED OUTPUT:
#     ----------------
#     Stack before sort_stack():
#     2
#     4
#     5
#     1
#     3

#     Stack after sort_stack:
#     1
#     2
#     3
#     4
#     5

# """