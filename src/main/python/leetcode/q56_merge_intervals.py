"""
Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals, and return an array of the non-overlapping intervals that cover all the intervals in the input.



Example 1:

Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
Explanation: Since intervals [1,3] and [2,6] overlap, merge them into [1,6].
Example 2:

Input: intervals = [[1,4],[4,5]]
Output: [[1,5]]
Explanation: Intervals [1,4] and [4,5] are considered overlapping.
Example 3:

Input: intervals = [[4,7],[1,4]]
Output: [[1,7]]
Explanation: Intervals [1,4] and [4,7] are considered overlapping.
"""


class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort(key=lambda element: element[0])
        output = [intervals[0]]

        def is_overlapping(interval1, interval2):
            if interval1[1] >= interval2[0]:
                return True
            return False

        def get_merged_interval(interval1, interval2):
            return [interval1[0], max(interval1[1], interval2[1])]

        for interval in intervals[1:]:
            if is_overlapping(output[-1], interval):
                output[-1] = get_merged_interval(output[-1], interval)
            else:
                output.append(interval)

        return output


if __name__ == "__main__":
    assert Solution().merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert Solution().merge([[4, 7], [1, 4]]) == [[1, 7]]
