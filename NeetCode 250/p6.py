
class Solution:
    
    def groupAnagrams(self, strings):
        outer = {}
        
        for item in strings:
            hash_map={}
            for i in item:
                if i not in hash_map:
                    hash_map[i] = 1
                else:
                    hash_map[i]+=1
            sorted_hash_maps = str(sorted(hash_map.items()))
            print(sorted_hash_maps)
            if sorted_hash_maps not in outer:
                outer[sorted_hash_maps] = [item]
            else:
                outer[sorted_hash_maps].append(item)
        output = []
        for items in outer.keys():
            output.append(outer[items])
        return (output)
    
ans = Solution()
print(ans.groupAnagrams(["act","pots","tops","cat","stop","hat"]))