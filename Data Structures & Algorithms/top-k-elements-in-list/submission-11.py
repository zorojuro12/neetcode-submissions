class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        freq = [[] for i in range(len(nums) + 1)]

        for n, cnt in count.items():
            freq[cnt].append(n)

        res = []
        for cnt in range(len(freq) - 1, 0, -1):
            if len(freq[cnt]) == 0:
                continue
            for num in freq[cnt]:
                res.append(num)
                if len(res) == k:
                    return res
        return res
