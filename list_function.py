#append(),insert(),

#append function in list#
#what is the used of append function
#add one element at the end of the list

List=[1,2,3,4,5,6]
List.append(90)
List.append(100)
print(List)

#insert function#
#insert an element at a specific  index
#List.insert(indexnumber,value)
#(90,34)= 90 is index and 34 is number
List.insert(2,9)
List.insert(90,34)
List.insert(-1,45)
List.insert(-90,56)
List.insert(-2,67)
print(List)

#exten()#
#adds a all element another  list to the current list

List1=[1,2,3,4]
List2=[5,6,7,8]
List1.extend(List2)
#list2 value is shift to list1 5678 are shifted to 1234
print(List1)
#List1=[1,2,3,4,6,7,8]
#list2=[5,6,7,8]
List2.extend(List1)#12345678 are shifted 5678
print(List2)#[5678] [123456]


#remove()#
# it is the function of list and removes the first occurence of the specified  value
#in this indexing is not work
num=[10,20,30,40,20,20]
num.remove(40)
num.remove(20)
#del num[:-1]
num.pop(1)# remove the value on the index
num.pop(0)
del num[3]
print(num)
