def topKFrequent(nums,k):
    #make hash map of the count
    hash_length = {}
    for item in nums:
        if item not in hash_length:
            hash_length[item] = 1
        else:
            hash_length[item] += 1
    

    
    sorted_by_keys_desc =  dict(sorted(hash_length.items(), key=lambda item: item[1], reverse=True))
    print(sorted_by_keys_desc)

    i=0
    output = []
    keys = list(sorted_by_keys_desc.keys())
    print(keys)
    while i<k:
        # print(keys[i])
        output.append(keys[i])
    
        i+=1
    print(output)
    return (output)
    #find the most frequent element till k times 
    # min_element_index  = 0 
    # output = [] 
    # for key in hash_length:
    #     #in if and else cases we directly append the result
    #     if len(output) == 0:
    #         min_element_index = 0
    #         output.append(key)
    #     elif len(output) <k:
    #         #check for min element
    #         if nums[min_element_index] > key:
    #             min_element_index = -1
    #         output.append(key)
    #     else:
            

topKFrequent([1,1,1,2,2,3],2)