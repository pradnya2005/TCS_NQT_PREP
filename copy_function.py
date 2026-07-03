#list function==copy()
# creates a copy of the list
list=[1,2,3,4,5]
list2=list.copy()
print(list2)

# hard code
List3=[]
for i in list:
    List3+=[i]    
print(List3)

List4=[]
i=0
while i<len(list):
    List4+=[list[i]]
    i+=1
print(List4)    

