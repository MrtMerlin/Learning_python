list = [8,7,12,4,9,6,5]

n = len(list)

for i in range(n):
    for j in range(0, n-i-1):
        if list[j] > list[j+1]:
            list[j], list[j+1] = list[j+1], list[j]

print(list)
