import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        new_stones = [-stone for stone in stones]
        heapq.heapify(new_stones)
        
        while len(new_stones) > 1:
            stone1 = -heapq.heappop(new_stones)
            stone2 = -heapq.heappop(new_stones)

            if stone1 == stone2:
                continue

            else:
                if stone2 > stone1:
                    heapq.heappush(new_stones, -(stone2 - stone1))
                else:
                    heapq.heappush(new_stones, -(stone1 - stone2))

        return -new_stones[0] if new_stones else 0