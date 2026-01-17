list = [1,2,3,4,5]

for int in list:
    if int == 4:
        break
    else:
        print(int)

for int in list:
    if int == 4:
        continue
    else:
        print(int)

for int in list:
    if int == 4:
        continue
    else:
        print(int)
else:
    print('default')
