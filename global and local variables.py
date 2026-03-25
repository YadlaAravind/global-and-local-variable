#globaland local variable
#first case
'''a=3
def check():
    print("inside value is:",a)
check()
print("outside value is:",a)'''
    

#second case
'''a=4
def check():
    a=5
    a=a**5
    print("inside value is:",a)
check()
print("outside value is:",a) '''

#third case of both local and variable
'''a=2
b=9
def check():
    a=10
    print("inside value is",a)
    a=3
    print("update value is:",a)
    b=13#local variable
    b=b+a
    print("value if b is:",b)
check()
print("a value is",a)
print("b value is",b)'''


#usage of global keyword
'''a=2

def check():
    global a
    print("inside value is",a)
    a=3
    print("update value is:",a)
    global b
    b=13#local variable
    b=b+a
    print("value if b is:",b)
check()
print("a value is",a)
print("b value is",b)'''
