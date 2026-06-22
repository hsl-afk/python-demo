numbers = [2, 5, 6, 1, 3, 8, 9, 10]
# sort = set()

# for i in numbers:
#     if i not in sort:
#         sort.add(i)
# ans = []
# for i in sort:
#     ans.append(i)
# print(ans)
n = len(numbers)
#bubble sort
for i in range(n):
    swapped = False
    for j in range(0,n-i-1):
        if numbers[j]>numbers[j+1]:
            numbers[j],numbers[j+1] = numbers[j+1],numbers[j]
            swapped = True  
        if swapped:
            break

print(numbers)