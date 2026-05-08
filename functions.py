#basic function

def greet():
    print("hello")

greet() # call function

# with parameter

def greet(name):
    print(f"hello,{name}!")

greet("Nanashi")

# with return value

def add(a, b):
    return a + b
    
result = add(9,12)
print(result)

# default parameters

def greet(name ="guest"):
    print(f"yoo, {name}")
    
greet()
greet("Nanashi")