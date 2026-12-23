class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        # init vars
        minheap = []
        # iterate thru arr and add distance, elt pair to minheap
        for n in arr:
            d = abs(x-n)
            heapq.heappush(minheap, [d, n])
        # pop k times and append to result arr
        res = []            
        for i in range(k):
            dist, val = heapq.heappop(minheap)
            res.append(val)
        # sort res arr
        res.sort()
        # return res
        return res