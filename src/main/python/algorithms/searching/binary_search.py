"""
Given a sorted array, search the position of an element
"""


def binary_search(arr, num_to_search, start, end):

    if arr[start] == num_to_search:
        return start
    if arr[end] == num_to_search:
        return end

    if arr[start]>num_to_search or arr[end]<num_to_search or start==end:
        return -1

    mid = int((start + end) / 2)
    if arr[mid] == num_to_search:
        return mid
    if arr[mid] > num_to_search:
        return binary_search(arr, num_to_search, start, mid)
    else:
        return binary_search(arr, num_to_search, mid+1, end)


if __name__ == "__main__":

    assert binary_search([1, 2, 3, 4, 5], 6, 0, 4) == -1
    assert binary_search([1, 2, 3, 4, 5], 0, 0, 4) == -1
    assert binary_search([1, 2, 3, 4, 5], 1, 0, 4) == 0
    assert binary_search([1, 2, 3, 4, 5], 3, 0, 4) == 2
    assert binary_search([1, 2, 3, 4, 5], 4, 0, 4) == 3
    assert binary_search([1, 2, 3, 4, 5], 5, 0, 4) == 4
    assert binary_search([1, 2, 3, 4], 1, 0, 3) == 0
    assert binary_search([1, 2, 3, 4], 2, 0, 3) == 1
    assert binary_search([1, 2, 3, 4], 3, 0, 3) == 2
    assert binary_search([1, 2, 3, 4], 4, 0, 3) == 3
    assert binary_search([1, 2], -1, 0, 1) == -1
    assert binary_search([1, 2], 3, 0, 1) == -1
    assert binary_search([1, 3], 2, 0, 1) == -1
