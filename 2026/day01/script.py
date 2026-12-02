from math import prod
from heapq import nlargest, nsmallest
from collections import Counter

heap = []

with open('input') as f:
    counts = Counter(map(int, f))

top3 = nlargest(3, counts, key=counts.get)
bottom3 = nsmallest(3, counts, key=counts.get)

print(f"stage1: {prod(top3)}\nstage2: {prod(bottom3)}")
