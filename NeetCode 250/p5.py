class sol:
    def longestCommonPrefix(self,strs):
        hash_map={}
        for item in strs:
            for i in range(len(item)):
                if i in hash_map.keys():
                    hash_map[i].append(item[i])
                else:
                    hash_map[i]= [item[i]]
        out = ""
        for key in hash_map.keys():
            if len(hash_map[key]) == len(strs) and len(set(hash_map[key]))==1:
                hash_map[key] = hash_map[key]
                out = out+hash_map[key][0]
            else:
                break
        return out





strs = ["bat","bag","bank","band"]
solo = sol()
print(solo.longestCommonPrefix(strs))


    