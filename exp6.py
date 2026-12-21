sname=input("enter the student name= ")
USN=input("enter the USN of a student= ")
M1=float(input("enter the marks of a first course= "))
M2=float(input("enter the marks of a second course= "))
M3=float(input("enter the marks of a third course= "))

Total=M1+M2+M3
Average=Total/2

print("\n       Student detail         ")
print("Name of the student = ",sname)
print("USN of the student  = ",USN)
print("Total marks         = ",Total)
print("Average marks       = ",Average)
