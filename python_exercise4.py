result = []
count = 0

def febonacci(a,b,n):
    c = a+b
    result.append(c)
    global count
    count +=1 
    while count<=n:
        febonacci(b,c,n)


a = 1
b = 1
result.append(a)
result.append(b)
n = int(input("Enter the number index: "))
febonacci(a,b,n-3)
print(result[n-1])

numbers = [23, 44, 5, 67, 1, 1, 2, 4, 5]
sum = 0
sum_count = 0
def sum_list():
    global sum,sum_count
    sum+=numbers[sum_count]
    sum_count+=1
    while sum_count<=len(numbers)-1:
        sum_list()
    
sum_list()
print(sum)