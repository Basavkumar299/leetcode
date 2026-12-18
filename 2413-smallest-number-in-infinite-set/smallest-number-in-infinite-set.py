import heapq
class SmallestInfiniteSet:
    def __init__(self):
        self.curr = 1
        self.heap = []
        self.added = set()
    def popSmallest(self) -> int:
        if self.heap:
            smallest = heapq.heappop(self.heap)
            self.added.remove(smallest)
            return smallest
        val = self.curr
        self.curr += 1
        return val
    def addBack(self, num: int) -> None:
        if num < self.curr and num not in self.added:
            self.added.add(num)
            heapq.heappush(self.heap, num)
