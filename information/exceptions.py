tuple = (1,2,3,4,5,6,7)

try:
    tuple.append(6)
    for each in tuple:
        print(each)
except AttributeError as e:
    print('something is wrong', e)
except IOError as e:
    print('File not found', e)