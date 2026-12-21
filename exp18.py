n=int(input("how many integer?"))
values=[]
for i in range(n):
    values.append(int(input("enter integer :")))
numbers=tuple(values)
print("tuple :",values)
print("maximum :",max(values))
print("minimum :",min(values))
item1=int(input("enter an value to count:"))
print("count :",numbers.count(item1))
item2=int(input("enter an value to find index:"))
A={1,2,3,4,5}
B={4,5,6,7,8}
print('Set A :',A)
print('Set B :',B)
print("union :",A|B)
print("intersection :",A&B)
print("difference(A-B):",A-B)
print("symmetric difference:",A^B)
emp={101:"anil",102:"bhavya",103:"chetan"}
print("initial :",emp)
emp[104]='deepa'
print('After add :',emp)
emp[102]='Bhavya Rao'
print('After update :',emp)
del emp[101]
print('After delete :',emp)
eID=int(input("enter employee ID to search :"))
if eID in emp:
    print("employee found :",emp[eID])
else:
    print("Employee ID not found")