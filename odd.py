# e=13
# if e%2==1:
#     print(f"the given number {e} is odd")
#
# e=13
# if e%2!=0:
#     print(f"the given number {e} is odd")
#
#
# #wap to check the given character is string data type
# y='python'
# if type(y)==str:
#     print(f"the given characters {y} is string")

#eval=automatic typecasting
x=eval(input("enter the data"))
if type(x) in (int,float,complex,bool):
    print("yes its a single valued datatype")


x=eval(input("enter the data"))
if isinstance(x,(int,float,complex,bool)):
    print("yes its single valued datatype")