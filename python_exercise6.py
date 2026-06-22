string = "PQRQRQRQ"
substring = "QRQ"
start = 0
count = 0
while True:
    pos = string.find(substring, start)
    if pos == -1:
        break
    count+=1
    start = pos + 1
print(count)