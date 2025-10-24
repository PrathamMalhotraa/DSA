def majorityElement(nums):
    hash_map = {}
    for item in nums:

        if item not in hash_map:
            hash_map[item] = 1
        else:
            hash_map[item] +=1
    # print(hash_map)
    max_count = 0
    result = None
    for item in hash_map:
        if hash_map[item] > max_count:
            max_count = hash_map[item]
            result = item
    return(result)

majorityElement([5,5,1,1,1,5,5])