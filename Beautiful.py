#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'beautifulPairs' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER_ARRAY A
#  2. INTEGER_ARRAY B
#

def beautifulPairs(A, B):
    from collections import Counter
    count_A = Counter(A)
    count_B = Counter(B)
    current_pairs = 0
    for num in count_A:
        if num in count_B:
            current_pairs += min(count_A[num], count_B[num])
    if current_pairs == len(A):
        return len(A) - 1
    else:
        return current_pairs + 1

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    A = list(map(int, input().rstrip().split()))

    B = list(map(int, input().rstrip().split()))

    result = beautifulPairs(A, B)

    fptr.write(str(result) + '\n')

    fptr.close()
    