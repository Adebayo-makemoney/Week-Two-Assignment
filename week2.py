my_list = []

my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)

my_list[1] = 15

my_list1 = [35, 45, 25]

my_list.extend(my_list1)

my_list.sort()



print(f'30 can be found in index: {my_list.index(30)}', my_list)