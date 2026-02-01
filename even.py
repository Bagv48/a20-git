# x='n'
# if x.islower():
#    a=x.upper()
#    print(f" the given character {a} is uppercase ")


# x='n'
# if ord("a")<=ord(x)<=ord("z"):
#     print(chr(ord(x)-32))

x=input("enter the character")
if ord("a")<=ord(x)<=ord("z"):
    print(chr(ord(x)-32)) #chr(110-32)