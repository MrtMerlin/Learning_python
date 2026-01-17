for data in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]:
    print(data)

for data in 'string':
    print(data)

for key,data in enumerate('strings'):
    if key % 2 == 0:
        print('the letter is an even location'.format(data))