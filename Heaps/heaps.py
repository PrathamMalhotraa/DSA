class Heap:
    def __init__(self):
        self.heap =[]
    
    
    def _left_child(self, index):
        return 2*index+1
    
    def _right_child(self, index):
        return 2*index+2
    
    def _parent(self,index):
        return int((index-1)/2)
    
    def swap(self,index1,index2):
        temp =self.heap[index1]
        self.heap[index1]= self.heap[index2]
        self.heap[index2]= temp
    
    def insert(self,value):
        self.heap.append(value)
        current = len(self.heap)-1
        parent_index = self._parent(current)
        if current ==0:
            return True
        else:
            while value > self.heap[parent_index] and current !=0:
                
                self.swap(current,parent_index)
                current = parent_index
                parent_index = self._parent(current)
        return True
    
    def sink_down(self,index):
        parent= index
        while True:
            left_index = self._left_child(parent)
            right_index  = self._right_child(parent)

            if left_index < len(self.heap) or right_index < len(self.heap):

                if (right_index>=len(self.heap) or self.heap[left_index] >= self.heap[right_index]) and left_index< len(self.heap):
                    if self.heap[left_index] > self.heap[parent]:
                        self.swap(parent, left_index)
                        parent = left_index
                    else:
                        return

                elif (left_index>=len(self.heap) or self.heap[left_index] < self.heap[right_index]) and right_index< len(self.heap):
                    if self.heap[right_index] >self.heap[parent]:
                        self.swap(parent, right_index)
                        parent = right_index 
                    else:
                        return
            else:
                return
    
    def _sink_down(self,index):
        parent = index
        largest = parent
        while True:
            left_child_index = self._left_child(parent)
            right_child_index  = self._right_child(parent)
            if left_child_index < len(self.heap) and self.heap[left_child_index]> self.heap[largest]:
                largest  = left_child_index
            if right_child_index < len(self.heap) and self.heap[right_child_index]> self.heap[largest]:
                largest = right_child_index
            if parent == largest:
                return
            self.swap(parent,largest)
            parent = largest

# [100, 99, 75, 58, 72, 61]
# [99, 72, 75, 58, 61]
    def remove(self):
        if len(self.heap) ==0:
            return None
        elif len(self.heap) ==1:
            return self.heap.pop()
        else:
            max_value = self.heap[0]
            self.heap[0] = self.heap.pop() #removes and return last item
            self.sink_down(0)
            return max_value

            
            
my_heap = Heap()
my_heap.insert(100)
my_heap.insert(75)
my_heap.insert(80)
my_heap.insert(55)
my_heap.insert(60)
my_heap.insert(50)
my_heap.insert(65)
print(my_heap.heap)
my_heap.remove()
my_heap.remove()
print(my_heap.heap)


    

    