# class Heap:
#     def __init__(self):
#         self.heap =[]
    
#     def find_left_child(self,index):
#         return index*2+1
    
#     def find_right_child(self,index):
#         return (index*2) +2
    
#     def find_parent(self,index):
#         return (index-1)//2
    
#     def swap(self,index1,index2):
#         temp = self.heap[index1]
#         self.heap[index1]= self.heap[index2]
#         self.heap[index2]= temp

#     def insert(self,value):
#         if len(self.heap) ==0:
#             self.heap.append(value)
        
#         else:
#             self.heap.append(value)
#             current = len(self.heap)-1
#             # print(current)
#             while True:
#                 parent = self.find_parent(current)
#                 print(current,"     ",parent)
#                 if self.heap[parent] >= self.heap[current] or current ==0:
#                     break
#                 else:
#                     self.swap(parent,current)
#                     current = parent
    
#     def sink_down(self, index):
#         left_child = self.find_left_child(index)
#         right_child = self.find_right_child(index)
#         len_heap = len(self.heap)
#         print(len_heap)
#         while True:
#             left_child = self.find_left_child(index)
#             right_child = self.find_right_child(index)
#             print("lc = ",left_child,"rc ",right_child)
#             if len_heap-1 < left_child:
#                 break
#             elif left_child < len_heap:
#                 print('in elif 1')
#                 if (right_child < len_heap):
#                     print('in rc if')
#                     if (self.heap[right_child] > self.heap[left_child]) and (self.heap[index]< self.heap[right_child]):
#                         self.swap(index,right_child)
#                         index = right_child
#                 elif  (self.heap[index] < self.heap[left_child]): #index getting out of range due to here
#                     print('in elif 2')
#                     self.swap(index,left_child)
#                     index = left_child
#                     print(index)
#                 else:
#                     break
                


             

#     def delete(self):
#         # either no node in the heap or one node in heap or more than two node in the heap
#         if len(self.heap) == 0:
#             return 0
#         elif len(self.heap) ==1:
#             return self.heap.pop()
#         else:
#             max_element = self.heap[0]
#             self.heap[0] = self.heap.pop()
#             print(self.heap[0])
#             self.sink_down(0)
#             return max_element


# max_heap = Heap()
# max_heap.insert(99)
# max_heap.insert(72)
# max_heap.insert(61)
# max_heap.insert(58)
# print(max_heap.delete())
# # print(max_heap.delete())
# # max_heap.insert(100)
# # max_heap.insert(75)
# print(max_heap.heap)

# def kth_smallest_element():


class MaxHeap:
    def __init__(self):
        self.heap = []

    def _left_child(self, index):
        return 2 * index + 1

    def _right_child(self, index):
        return 2 * index + 2

    def _parent(self, index):
        return (index - 1) // 2

    def _swap(self, index1, index2):
        self.heap[index1], self.heap[index2] = self.heap[index2], self.heap[index1]

    def insert(self, value):
        self.heap.append(value)
        current = len(self.heap) - 1

        while current > 0 and self.heap[current] > self.heap[self._parent(current)]:
            self._swap(current, self._parent(current))
            current = self._parent(current)

    def _sink_down(self, index):
        max_index = index
        while True:
            left_index = self._left_child(index)
            right_index = self._right_child(index)

            if (left_index < len(self.heap) and 
                    self.heap[left_index] > self.heap[max_index]):
                max_index = left_index

            if (right_index < len(self.heap) and 
                    self.heap[right_index] > self.heap[max_index]):
                max_index = right_index

            if max_index != index:
                self._swap(index, max_index)
                index = max_index
            else:
                return
                       
    def remove(self):
        if len(self.heap) == 0:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        max_value = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sink_down(0)

        return max_value

heap = MaxHeap()
heap.insert(1)
heap.insert(2)
heap.insert(3)
heap.insert(4)
heap.insert(5)
print(heap.heap)