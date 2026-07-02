#identity operator#
# to check whether two variable refer to the same object 

a=[4,5,6]
b=a
c=[4,5,6]
print(a is b)
print(a is c)
print(a==c)