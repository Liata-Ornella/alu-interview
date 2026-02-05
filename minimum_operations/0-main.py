#!/usr/bin/python3
minOperations = __import__('0_minoperations').minOperations

n = 4
print("Min # of operations to reach {} char: {}".format(n, minOperations(n)))

n = 12
print("Min # of operations to reach {} char: {}".format(n, minOperations(n)))

n = 21
print("Min # of operations to reach {} char: {}".format(n, minOperations(n)))

n = 0
print("Min # of operations to reach {} char: {}".format(n, minOperations(n)))
