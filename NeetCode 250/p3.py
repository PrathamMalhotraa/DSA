def isAnagram(s,t):
    s_hashmap = {}
    t_hashmap = {}
    for item in s:
        if item in s_hashmap.keys():
            s_hashmap[item] +=1
        else:
            s_hashmap[item] = 1
    # print(s_hashmap)
    for item in t:
        if item in t_hashmap.keys():
            t_hashmap[item] +=1
        else:
            t_hashmap[item] = 1
    if s_hashmap == t_hashmap:
        return True
    return False

print(isAnagram('prat','part'))
