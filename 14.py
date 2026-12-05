dict1 = {1:67, 3: 99, 4:99, 17:90}

print(dict1)

list1 = []

for i in dict1.values():

 list1.append(i)

ele = int(input('Enter the marks for which you need the frequency:'))

print('Frequency of', ele, 'is',list1.count(ele))


