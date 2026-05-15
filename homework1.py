name = str(input("enter your name= "))
eng = float(input("Enter marsk of English ="))
math =float (input("Enter marsk of Math ="))
com = float (input("Enter marsk of Computer ="))
nep = float (input("Enter marsk of Nepali ="))
sci = float (input("Enter marsk of Science ="))
Sum = (float(eng) + float(math) + float(com) + float(nep) + float(sci))
print (name)
print ("Total=")
print(Sum)
if eng >= 65 and math >= 65 and com >= 65 and nep >= 65 and sci >= 65:
    print("You got first division.")
elif eng >= 50 and math >= 50 and com >= 50 and nep >= 50 and sci >= 50:
    print("You got second division.")    
elif eng >= 30 and math >= 30 and com >= 30 and nep >= 30 and sci >= 30:
    print("You got third division.")
else:
    print("You failed.")