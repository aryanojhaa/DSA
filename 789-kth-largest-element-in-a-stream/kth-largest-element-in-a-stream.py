class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.min_heap = nums
        self.size = len(nums)
        heapify(nums)
        self.k = k


        while self.size > self.k:
            heappop(self.min_heap)
            self.size -= 1


    def add(self, val: int) -> int:
        heappush(self.min_heap, val)
        self.size += 1


        if self.size > self.k:
            heappop(self.min_heap)


        return self.min_heap[0]