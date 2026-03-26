list1 = [1,2,3]
list2 = [4,5,6]
list3 = [7,8,9]
result = list(map(lambda x,y,z:x +y +z,list1,list2,list3))
print("List1:",list1)
print("List2:",list2)
print("List3:",list3)
print("Sum of three lists:",result)