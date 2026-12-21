s=input("enter the sentence                 :")
r=input("enter the characters to be count   :")
p=input("enter the substring to be count    :")
w=input("enter the word :")
print("The occurance of the character       :",s.count(r))
print("The occurance of the given substring :",s.count(p))
print("The replaced word                    :",s.replace(w,'hate'))
words=s.split()
print("The Splitted sentence is             :",words)
print("The joined word using '-' is         :","-".join(words))
print(" Tittlecase of the sentence is       :",s.title())

 