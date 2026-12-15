d = {'b': 3, 'a': 1, 'c': 2}

print("Original Dictionary:", d)

print("Sorted by Keys:", dict(sorted(d.items())))

print("Sorted by Values:", dict(sorted(d.items(), key=lambda x: x[1])))