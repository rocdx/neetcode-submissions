class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for num in nums:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1

        by_count = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))
        keys = list(by_count.keys())

        res = []
        for i in range(0, k):
            res.append(keys[i])
        return res
