name = str(input ("enter your name="))
age = int(input ("enter your age="))
height =float(input ("enter your height(in ft)="))
gender = bool(input ("Are you male?= "))
status = bool(input ("are you single?="))
eng =float(input("Marks of english="))
math =float(input("Marks of maths="))
sci =float(input("Marks of science="))
com =float(input("Marks of computer="))
per = (eng+ math+sci+com)/4
                                         
print(name)
print(age)
print(height)
print(gender)
print(status) 
print(per)

if age>18:
    print("you can vote")
else: 
    print("you can not vote")
     
if per>60:
    print("First division")
elif per>40:
    print("second division")
elif per>32:
    print("Third division")
else:
    print("Fail") 