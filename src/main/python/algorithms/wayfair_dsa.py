#!/bin/python3

import math
import os
import random
import re
import sys


#
# Complete the 'addLargeNumbers' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. STRING a
#  2. STRING b
#


def addLargeNumbers(a, b):
    # Write your code here

    a = a.replace(',', '')
    b = b.replace(',', '')

    if len(a) < len(b):
        temp = a
        a = b
        b = temp

    while len(b) < len(a):
        b = '0' + b

    carry_digit = 0
    total = ''
    num_digits_since_last_comma = 0
    for i in range(len(a) - 1, -1, -1):

        if num_digits_since_last_comma == 3:
            total = ',' + total
        num_digits_since_last_comma = num_digits_since_last_comma % 3

        curr_sum = int(a[i]) + int(b[i]) + carry_digit
        next_digit = str(curr_sum % 10)
        carry_digit = int(curr_sum / 10)
        total = next_digit + total
        num_digits_since_last_comma = num_digits_since_last_comma + 1

    if carry_digit == 1:
        if num_digits_since_last_comma == 3:
            total = '1,' + total
        else:
            total = '1' + total

    return total


def fibonacci(n):
    num_1 = "1"
    num_2 = "1"
    if n == 1:
        return "1"
    if n == 2:
        return "1"
    for i in range(3, n + 1):
        temp = num_2
        num_2 = addLargeNumbers(num_1, num_2)
        num_1 = temp

    return num_2


if __name__ == '__main__':
    a = '8,761,243'
    b = '12,439'
    assert addLargeNumbers(a, b) == '8,773,682'

    a = '12,439'
    b = '8,761,243'
    assert addLargeNumbers(a, b) == '8,773,682'

    a = '0'
    b = '0'
    assert addLargeNumbers(a, b) == '0'

    a = '500'
    b = '500'
    assert addLargeNumbers(a, b) == '1,000'

    assert fibonacci(1) == '1'
    assert fibonacci(2) == '1'
    assert fibonacci(3) == '2'
    assert fibonacci(10) == '55'
    assert fibonacci(9) == '34'
