class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        n = defaultdict(int)
        for x in nums:
            n[x] += 1
        
        m = []
        for x, y in n.items():
            m.append([y,x])
        m.sort()

        res = []
        while len(res) < k:
            res.append(m.pop()[1])
        print(res)
        return res            