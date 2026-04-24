class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        things = {}
        for x in strs:
            if ''.join(sorted(x)) not in things:
                things[''.join(sorted(x))] = [x]
            else:
                things[''.join(sorted(x))].append(x)
        return list(things.values())

