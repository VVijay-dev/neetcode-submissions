class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        hash_map = defaultdict(list)

        for idx,word in enumerate(strs):
            sortedd = sorted(word)
            hash_map["".join(sortedd)].append(strs[idx])
        return list(hash_map.values())

        