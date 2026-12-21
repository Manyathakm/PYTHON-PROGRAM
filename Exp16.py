numbers=[10,40,20,50,30]
print("original list  :",numbers)

numbers.insert(2,99)
print("After insert :",numbers)

numbers.remove(50)
print("After deletion :",numbers)

numbers.sort()
print("sorted (asending):",numbers)

numbers.reverse()
print("Revesed  :",numbers)

names=("Rahul","Divya","Arjun","Rahul","Meena")
print("Tuple of names :",names)
print("Total names  :",len(names))
print("count of 'Rahul' :",names.count("Rahul"))
print("Index of 'Arjun' : ",names.index("Arjun"))

students={"4MT24EC001":"Rahul","4MT24EC002":"Divya"}
print("After adding :",students)
students["4MT24EC001"]="Rahul kumar"
print("after updating :",students)
print("All USNs (keys):",list(students.keys()))
print("All Names(values):",list(students.values()))


def display_list(my_list):
    print("list contents:")
    for item in my_list:
        print("",item)
        
def display_tuple(my_Tuple):
    print("Tuple concents:")
    for item in my_Tuple:
        print("",item)
        
def display_dict(my_dict):
    print("Dictionary contents:")
    for key, value in my_dict.items():
        print("",key,"->",value)
display_list([1,2,3])
display_tuple(("red","green","blue"))
display_dict({"a":1,"b":2})                 