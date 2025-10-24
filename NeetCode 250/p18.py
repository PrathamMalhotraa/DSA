def longestConsecutive(nums):
 # make keys
    lcs_hashMap = {}
    for i in nums:
        if i-1 not in nums:
            lcs_hashMap[i]= [i]
    print(lcs_hashMap)

    #find lcs
    max = 0
    hm_keys = list( lcs_hashMap.keys())
    print(hm_keys)
    temp = None
    while len(hm_keys) !=0:

        if len(lcs_hashMap[hm_keys[0]]) ==1:
            temp = hm_keys[0]
            temp_list = [hm_keys[0]]

        if temp+1 in nums:
            nums.remove(temp+1)
            temp = temp+1
            temp_list.append(temp)
            lcs_hashMap[hm_keys[0]].append(temp)
            print(temp_list)
                
        else:
            if len(lcs_hashMap[hm_keys[0]])> max:
                max = len(lcs_hashMap[hm_keys[0]])
            hm_keys.pop(0)
    return( max)



        
  
longestConsecutive([2,20,4,10,3,4,5])           








