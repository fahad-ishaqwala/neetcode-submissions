class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        val = {}
        for n in nums:
            val[n] = 1 + val.get(n, 0)
        
        result = []
        # Step 2: Create buckets for frequencies 0 to n
        # Each bucket stores numbers with that frequency
        buckets = [[] for i in range(len(nums) + 1)]
        #print(buckets)

        for key, v in val.items():
            buckets[v].append(key)
        
        #print(buckets)

        for i in range(len(buckets)-1,0,-1):
            for num in buckets[i]:
                result.append(num)
                if len(result) == k:
                    return result