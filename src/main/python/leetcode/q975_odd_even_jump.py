class Solution(object):

    def find_min_ge(self, x, rem_arr):
        min_val = float("inf")
        min_idx = 100000
        for k in range(0, len(rem_arr)):
            if rem_arr[k] >= x and rem_arr[k] < min_val:
                min_idx = k
                min_val = rem_arr[k]
        return min_idx

    def find_max_le(self, x, rem_arr):
        max_val = float("-inf")
        max_idx = 100000
        for k in range(0, len(rem_arr)):
            if rem_arr[k] <= x and rem_arr[k] > max_val:
                max_idx = k
                max_val = rem_arr[k]
        return max_idx

    def oddEvenJumps(self, arr):

        good_start_points = 1

        is_good_even_jump = [False for _ in range(len(arr))]
        is_good_odd_jump = [False for _ in range(len(arr))]

        is_good_odd_jump[len(arr) - 1] = True
        is_good_even_jump[len(arr) - 1] = True

        for i in range(len(arr) - 2, -1, -1):
            next_idx_odd_jump = i + 1 + self.find_min_ge(arr[i], arr[i+1:])
            next_idx_even_jump = i + 1 + self.find_max_le(arr[i], arr[i+1:])

            if next_idx_odd_jump < 100000:
                is_good_odd_jump[i] = is_good_even_jump[next_idx_odd_jump]

            if next_idx_even_jump < 100000:
                is_good_even_jump[i] = is_good_odd_jump[next_idx_even_jump]

            if is_good_odd_jump[i]:
                good_start_points += 1

        return good_start_points

    def oddEvenJumps_brute_force(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        good_start_points = 1
        if len(arr) == 1:
            return good_start_points

        def find_j(curr_val, rem_array, jump):
            if jump == 1:
                # Find index with the smallest number lt or eq curr_val in the remaining array
                idx = self.find_min_ge(curr_val, rem_array)
            else:
                # Find index with the largest number st or eq curr_val in the remaining array
                idx = self.find_max_le(curr_val, rem_array)
            return idx

        # Traverse back from the second last element all the way to 0
        for i in range(len(arr) - 2, -1, -1):
            j = i
            next_jump = 1  # 1 represents Odd, 0 represents Even
            while True:
                j = j + 1 + find_j(arr[j], arr[j + 1:], next_jump)
                if j >= 100000:
                    break
                if j == len(arr) - 1:
                    good_start_points += 1
                    break
                next_jump = (next_jump + 1) % 2

        return good_start_points


if __name__ == '__main__':
    s = Solution()
    assert(s.oddEvenJumps_brute_force([1]) == 1)
    assert(s.oddEvenJumps_brute_force([10, 13, 12, 14, 15]) == 2)
    assert (s.oddEvenJumps_brute_force([5, 1, 3, 4, 2]) == 3)

    assert (s.oddEvenJumps([1]) == 1)
    assert (s.oddEvenJumps([10, 13, 12, 14, 15]) == 2)
    assert (s.oddEvenJumps([5, 1, 3, 4, 2]) == 3)

