import heapq
from typing import List

class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        if multiplier == 1:
            return [x % 1000000007 for x in nums]
        
        MOD = 1000000007
        n = len(nums)
        mx = max(nums)
        
        # Min-heap storing (value, index)
        heap = [(val, i) for i, val in enumerate(nums)]
        heapq.heapify(heap)
        
        # Phase 1: Heap operations until elements reach the maximum range
        while k > 0 and heap[0][0] * multiplier <= mx:
            val, idx = heapq.heappop(heap)
            heapq.heappush(heap, (val * multiplier, idx))
            k -= 1
            
        # Phase 2: Batch processing remaining k operations using modular exponentiation
        full_cycles = k // n
        extra = k % n
        
        # Sort remaining items in heap to distribute extra multipliers cleanly
        sorted_heap = sorted(heap)
        
        res = [0] * n
        for rank, (val, idx) in enumerate(sorted_heap):
            power = full_cycles + (1 if rank < extra else 0)
            mult_factor = pow(multiplier, power, MOD)
            res[idx] = (val % MOD * mult_factor) % MOD
            
        return res