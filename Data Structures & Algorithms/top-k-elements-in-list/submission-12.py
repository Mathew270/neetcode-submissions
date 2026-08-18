from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        count = [[] for i in range(len(nums) + 1)]

        count_dict = Counter(nums)

        for key in count_dict:
            count[count_dict[key]].append(key)

        for nums_list in count[::-1]:
            res.extend(nums_list)
            if len(res) == k:
                return res

        return res

        