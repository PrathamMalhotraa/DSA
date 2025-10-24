class HashTable:
    def __init__(self,size =7):
        self.hash_map = [None]*size
    
    def __hash(self,key):
        my_hash=0
        for letter in key:
            my_hash = (my_hash + ord(letter)*23 )% len(self.hash_map)
        return my_hash
    
    def print_table(self):
        for i,val in enumerate(self.hash_map):
            print(i,':',val)
    
    def set_item(self,key,value):
        index = self.__hash(key)
        # print(index )
        if self.hash_map[index] is None:
            self.hash_map[index] = []
        self.hash_map[index].append([key,value])
    
    def get_item(self,key):
        index = self.__hash(key)
        #check if values are there at the index
        if self.hash_map[index] is not None:
            for i in range(len(self.hash_map[index])):
                if key == self.hash_map[index][i][0]:
                    return self.hash_map[index][i][1]
        return None
    
    def keys(self):
        all_keys = []
        for i in range(len(self.hash_map)):
            if self.hash_map[i] is not None:
                for j in range(len(self.hash_map[i])):
                    all_keys.append(self.hash_map[i][j][0])
        return all_keys

def item_in_common(list1,list2):
    dict1= {}
    for item in list1:
        dict1[item]=True
    for item in list2:
        if item in dict1:
            return True
    return False
def find_duplicates(input):
    my_dict ={}
    duplicates=[]
    for item in input:
        if item not in my_dict:
            my_dict[item]=True
        else:
            duplicates.append(item)
    return duplicates

# print(find_duplicates(input = [4, 3, 2, 7, 8, 2, 3, 1]))    

def first_non_repeating_char(input):
    #make the hash map
    hash_map={}
    for item in input:
        if item not in hash_map:
            hash_map[item]=1
        else:
            hash_map[item]+=1
    # print(hash_map)
    for item in input:
        if hash_map[item] ==1:
            return item
# first_non_repeating_char('hello')


def make_hash_maps(stringi):
    hash_map = {}
    for item in stringi:
        if item not in hash_map:
            hash_map[item] = 1
        else:
            hash_map[item]+=1
    sorted_hash_maps = sorted(hash_map.items())
    # print(hash_map)
    print(sorted_hash_maps)
    return (str(sorted_hash_maps))


def group_anagrams(strings):
    outer = {}
    for item in strings:
        hash_map = make_hash_maps(item)
        if hash_map not in outer:
            outer[hash_map] = [item]
        else:
            outer[hash_map].append(item)
    output = []
    for items in outer.keys():
        output.append(outer[items])
    return (output)
        
# group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])


def two_sum(input_list, target):
    index= 0
    for i in input_list:
        res = target-i
        if res in input_list:
            if res == i:
                if input_list.count(i) >1:
                    temp = input_list[index+1]
                    index1 = input_list.index(i)
                    index2 = temp.index(i)
                    return [index1,index2]
                    

            if res<0:
                res = -res
                
            index1 = input_list.index(i)
            index2 = input_list.index(res)
            return [index1,index2]
        index+=1
    return []
    
    
    
# print(two_sum([5, 1, 7, 2, 9, 3], 10))  
# print(two_sum([4, 2, 11, 7, 6, 3], 9))  
# print(two_sum([10, 15, 5, 2, 8, 1, 7], 12))  
# print(two_sum([1, 3, 5, 7, 9], 10))  
# print ( two_sum([1, 2, 3, 4, 5], 10) )
# print ( two_sum([1, 2, 3, 4, 5], 7) )
# print ( two_sum([1, 2, 3, 4, 5], 3) )
# print ( two_sum([], 0) )


def subarray_sum(input_arr, target):
    print(input_arr)
    i=0
    start_index = i
    end_index=0
    sum=-0
    while i < len(input_arr) and sum != target:
        #calulate the sum while its less than our target
        
        if sum < target:
            print('in if ')
            sum += input_arr[i]
            i+=1
        elif sum > target:
            print('in elif 1')
            i= start_index
            i+=1
            start_index =i
            sum = -0

        print(i, '=i  sum= ',sum)
    end_index = i-1
    return start_index,end_index





# nums = [1, 2, 3, 4, 5]
# target = 9
# print ( subarray_sum(nums, target) )

# nums = [-1, 2, 3, -4, 5]
# target = 0
# print ( subarray_sum(nums, target) )

# nums = [2, 3, 4, 5, 6]
# target = 3
# print ( subarray_sum(nums, target) )

# nums = []
# target = 0
# print ( subarray_sum(nums, target) )



# """
#     EXPECTED OUTPUT:
#     ----------------
#     [1, 3]
#     [0, 3]
#     [1, 1]
#     []

# """


# WRITE LONGEST_CONSECUTIVE_SEQUENCE FUNCTION HERE #
#                                                  #
#                                                  #
#                                                  #
#                                                  #
####################################################
def longest_consecutive_sequence(input_arr):
    input_set = set(input_arr)
    hash_map = {}
    max_length = 0
    for item in input_set:
        hash_map[item]= [[],[]] #0 for temp_g and 1 for temp_l
        temp_g = item+1
        temp_l = item-1
        hash_map[item][0].append(item)
        hash_map[item][1].append(item)
        while True:

            if temp_g in input_set:
                hash_map[item][0].append(temp_g)
                
            if temp_l in input_set:
                hash_map[item][1].append(temp_l)
                
            if temp_l not in hash_map[item][1] and temp_g not in hash_map[item][0]:
                break
            temp_g = temp_g+1
            temp_l -=1
        temp_g_len = len(hash_map[item][0])
        temp_l_len = len(hash_map[item][1])
        temp_len = 0
        if temp_g_len >= temp_l_len:
            temp_len = temp_g_len
        else:
            temp_len = temp_l_len
        if temp_len > max_length:
            max_length = temp_len
    print(hash_map)
    print(max_length)






print( longest_consecutive_sequence([5, 2, 99, 3, 4, 1, 100]) )



"""
    EXPECTED OUTPUT:
    ----------------
    4

"""



# my_hash_table  = HashTable()
# # my_hash_table.print_table()
# my_hash_table.set_item('lumber',1400) 
# my_hash_table.set_item('washers',50)
# my_hash_table.set_item('bolts',1400)
# my_hash_table.print_table()
# print(my_hash_table.get_item('lumber'))
# print(my_hash_table.keys())







    
        