while True:
    print("             MENUE          ")
    print("1.Even or odd")
    print("2.Largst of 3 number")
    print("3.multiplication table of a number")
    print("4.prime number")
    print("5.exit the program")
    choice=int(input("enter the choice :"))
    if(choice==1):
        num=int(input("enter the number"))
        if(num%2==0):
            print(f"{num} is an even number")
        else:
            print(f"{num} is an odd number")
    elif(choice==2):
        n1=int(input("enter the fisrt number  :"))
        n2=int(input("enter the second number :"))
        n3=int(input("enter the third number  :"))
        if(n1>n2) and (n1>n3):
            print(f"{n1} is greater than {n2} and {n3}")
        elif(n2>n1) and (n2>n3):
            print(f"{n2} is greater than {n1} and {n3}")
        else:
            print(f"{n3} is greater than {n1} and {n2}")
    elif(choice==3):
        s=int(input("enter the number :"))
        multi=1
        for i in range(1,11):
            multi=s*i
            print(f"{s}*{i}={multi}")
    elif(choice==4):
        start=int(input("enter starting range:"))
        end=int(input("enter ending range:"))
        print("prime number between",start,"and",end,'are')
        for num in range (start,end+1):
            if num>1:
                for i in range(2,num):
                    if num%i==0:
                        break
                else:
                    print(num,end="")
    elif choice==5:
         print("Exiting the program")
         break
    else:
         print("Invalid choice!Please try again")               
        
        
                