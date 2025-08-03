import heapq as hq
maxHeap = []
hq.heappush(maxHeap, -2)
hq.heappush(maxHeap, -4)
hq.heappush(maxHeap, -1)
hq.heappush(maxHeap, -5)
print(-1*maxHeap[0])
while (len(maxHeap) > 0):
    print(-1*hq.heappop(maxHeap))
