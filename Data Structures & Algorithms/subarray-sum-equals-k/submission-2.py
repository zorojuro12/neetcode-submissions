class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hashmap = {0:1}
        curSum = 0
        res = 0

        for num in nums:
            curSum += num
            diff = curSum - k

            if diff in hashmap:
                res = hashmap.get(diff, 0) + res

            hashmap[curSum] = hashmap.get(curSum, 0) + 1

        return res


