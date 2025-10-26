"""
The median is the middle value in an ordered integer list. If the size of the list is even, there is no middle value, and the median is the mean of the two middle values.

For example, for arr = [2,3,4], the median is 3.
For example, for arr = [2,3], the median is (2 + 3) / 2 = 2.5.
Implement the MedianFinder class:

MedianFinder() initializes the MedianFinder object.
void addNum(int num) adds the integer num from the data stream to the data structure.
double findMedian() returns the median of all elements so far. Answers within 10-5 of the actual answer will be accepted.


Example 1:

Input
["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"]
[[], [1], [2], [], [3], []]
Output
[null, null, null, 1.5, null, 2.0]
"""

import heapq

import heapq


class MedianFinder(object):

    def __init__(self):
        self.minHeap = [float("inf")]
        self.maxHeap = [float("inf")]

    def addNum(self, num):
        """
        :type num: int
        :rtype: None
        """

        if num >= -self.maxHeap[0]:
            heapq.heappush(self.minHeap, num)
        else:
            heapq.heappush(self.maxHeap, -num)

        if len(self.minHeap) > len(self.maxHeap) + 1:
            heapq.heappush(self.maxHeap, -heapq.heappop(self.minHeap))

        if len(self.maxHeap) > len(self.minHeap):
            heapq.heappush(self.minHeap, -heapq.heappop(self.maxHeap))

    def findMedian(self):
        """
        :rtype: float
        """
        if (len(self.maxHeap) + len(self.minHeap)) % 2 == 0:
            return (-self.maxHeap[0] + self.minHeap[0]) / 2
        else:
            return self.minHeap[0]


if __name__ == "__main__":
    medianFinder = MedianFinder();
    medianFinder.addNum(1);
    medianFinder.addNum(2);
    assert medianFinder.findMedian() == 1.5
    medianFinder.addNum(3);
    assert medianFinder.findMedian() == 2.0
