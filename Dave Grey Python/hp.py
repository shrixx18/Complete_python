import heapq as hq
minHeap = []
hq.heappush(minHeap, 1)
hq.heappush(minHeap, 4)
hq.heappush(minHeap, 0)
hq.heappush(minHeap, 2)
print(minHeap[0])
while (len(minHeap) > 0):
    print(hq.heappop(minHeap))
