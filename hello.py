"""
    String Formatting in Python
"""
"""
String formatting means inserting values 
(variables, expressions) into a string
in a clean and readable way.
3 ways of String Formatting in Python
-----------------------------------------------
1.Old Style Formatting (% operator)
%s----->String
%d----->Integer
%f---->Float
%.2f--->Float(2decimals)
%.3f--->Float(3decimals)


2) .format() Method in Python
.format() is a string method used to insert values 
 into a string using {} placeholders.



3)f-Strings in Python (Formatted String Literals)
--->An f-String is a simple way to put variables 
                    or
           values inside a string.

--->You just put f before the string 
    and write the variable inside {}.
"""

"""
    inbuilt function informations
--------------------------------------------------

                input()
input() always takes user input as a string, so type 
conversion is required for numeric operations.

syntax :---> var_name=input("Enter the data/element")


                print()
print() is a built-in Python function used to display output on the screen'
"""

#
# new=input("Enter the data")
# print(new)
# print(type(new))

# new=complex(input("Enter the data"))
# print(new)
# print(type(new))


'''
a=input("enter the data")
#single value data type
a=int(input("enter the data"))
a=float(input("enter the data"))
a=complex(input("enter the data"))
a=bool(input("enter the data"))

collection data type
b=str(input("enter the value")
b=list(input("enter the value")
b=tuple(input("enter the value")
b=set(input("enter the value")
b=dict(input("enter the value")







'''

Jan
30 - 3: 45
pm
"""
                Conditional statement

Conditional statement types

1.Simple if condition

2.if-else condition

3.elif condition

4.nested if-else condition

"""

"""
            simple if condition
The if statement checks a condition and executes 
the block of code only when the condition is true;
otherwise, the block is skipped.
"""

'''
#wap to check the given number is even
a=20
if a%2==0:
    print(f"The given number {a} is even")

b=int(input("enter the number"))
if b%2==0:   #if 3%2==0
    print(f"The given number {b} is even")
'''

'''
#wap to check the given number is odd
e=13
if e%2==1:
    print(f"The given number {e} is odd")

if e%2!=0:
    print(f"The given number {e} is odd")
'''

'''
#wap  to check the given number is even without
#useing % operator
s=11
if (s//2)*2==s:
    print(f"The given number {s} is even")
'''
'''
x=17
if (x&1)==1:
    print(f'The given number {x} is odd')

y=16
if(y&1)==0:
    print(f'The given number {y} is even')
'''
'''
e=60
if e==(e//2)+(e//2):
    print(f'The given number {e} is even')
'''

'''
#wap to check the given character is uppercase
s="PYTHOn"
if s.isupper():
    print(f'The given string {s} is upper case')


x="T"
if ord("A")<=ord(x)<=ord("Z"):
    print(f'the given character {x} is upper case')

x="T"
if 65<=ord(x)<=90:
    print(f'the given character {x} is upper case')


#wap to check the given character is lowercase
q="b"
if 97<=ord(q)<=122:
    print(f'the given character {q} is lower case')

q="b"
if ord("a")<=ord(q)<=ord("z"):
    print(f'the given character {q} is lower case')
'''

'''
z="7234567876543"
if z.isdigit():
    print(f'the given number {z} is digit')

w="8"
if ord("0")<=ord(w)<=ord("9"):
#   48<=56<=57
    print(f'the given number {w} is digit')
'''























































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































