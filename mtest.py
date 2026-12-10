a = [2, 3, 4, 4, 8, 9]
q = 3

for number in a:
    if number >= 3:
        print(number)
    else:
        print(-1)



# Task: the first not small.

# Given an sorted in ascending order a out of n integers (which may repeat).
# Then, q queries are given.
# In each query, a number x is specified.
# For each query, you need to output the index (zero-based) of the first element in the array that is not less than x.
# If no such element exists, output -1.

# Input data: the first line contains n and q.
# The second line contains n numbers: a[0], a[1], ..., a[n-1].
# Each of the following q lines contains a single number x.

# Constraints: 1 =< n, q =< 2*10^5, and the absolute value of each number does not exceed.
