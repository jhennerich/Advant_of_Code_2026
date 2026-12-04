from collections import Counter
import math

with open("myday1.txt") as f:
    ids = [int(x) for x in f.read().split()]

top_three_ids = [item_id for item_id, _ in Counter(ids).most_common(3)]
print(math.prod(top_three_ids))
