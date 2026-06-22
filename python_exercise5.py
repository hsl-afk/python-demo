numbers = [9, 4, 8, 10, 2, 4, 8, 3, 14, 4, 8]
target = 12
seen = set()
pairs = set()
for num in numbers:
    complement = target - num
    if complement in seen:
        pair = tuple(sorted((num, complement)))
        pairs.add(pair)
    seen.add(num)

result = [list(pair) for pair in pairs]
print(result)