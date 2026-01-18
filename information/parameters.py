list1 = [1,2,3,4,5,6,7,8,9,10]

def function_name(lists):
    'This will simply demonstrate by reference'
    lists.append([11, 12, 13, 14, 15, 16, 17, 18, 19, 20])
    return

# print ("The values are: {0}", list1)

print("This is the value: ", list1)
function_name(list1);
print("This is the value: ", list1)