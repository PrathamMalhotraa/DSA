def two_sum(nums,target):
    hash_map = {}
    for i in range(len(nums)):
        diff = target-nums[i]
        if diff not in hash_map.keys():
            hash_map[diff] = i
        elif diff in hash_map:
            return [i,hash_map[diff]]


                
print(two_sum([5,5],10))
 