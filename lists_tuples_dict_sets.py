#lists

fruits = ["watermelon","grape","papaya"]

#indexing
print(fruits[1])
print(fruits[-1])

#Methods
fruits.append("melon")
fruits.insert(1,"melon")
fruits.pop()
fruits.sort()
fruits.reverse()
print(len(fruits))


#tuples

num = (1,2,3,4,5)

print(len(num))
print(num[0])
print(num[-1])
print(num[::1])
    
# unpacking
a ,b ,c = (10,20,30)
print(a,b,c)

#dict

student = {
    "name": "Nanashi",
    "age": 20,
    "Rank": 1
}

# Access
print(student["name"])
print(student.get("age"))
print(student.get("city", "N/A"))

# Add / Update
student["city"] = "New York"
student["age"] = 21      

# Delete
del student["city"]
student.pop("Rank")

# Methods
print(student.keys())   
print(student.values()) 
print(student.items())   
print(len(student))      


#sets
s = {1, 2, 3, 4, 4, 5}

s.add(6)
s.remove(3)
s.discard(10)
s.pop()
print(len(s))

# Set Operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)
print(a & b)
print(a - b)
print(a ^ b)