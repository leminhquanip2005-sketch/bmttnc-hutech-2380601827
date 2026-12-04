from itertools import permutations

data = [1, 2, 3]
perms = list(permutations(data))

print(f"Tong so hoan vi: {len(perms)}")
for p in perms:
    print(list(p))