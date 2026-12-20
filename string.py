#  A string is a series of characters.
# In Python, anything inside quotes is a string. and you can use either single or double quotes.
 
#  double quotes = "Hello world"
# single quotes = 'hello world'

name = "world"
print("Hello, " + name)

# Indexing String 

My_string = "School"
print(My_string[0:5])

# Traversing a string 

my_string = "string"
l = len(my_string)   # len() function returns the length of string
for i in range(0,1):
    print(my_string[i])
    
    
    
# Concatenation of string 
my_string1 = "Middle"
my_string2 = "School"
final_string = my_string1 + my_string2
print(final_string)


# Comparison Operators
result = ("college" == "college")
print(result)

result = ("college" == "COLLEGE")
print(result)

result = ("college" > "COLLEGE")
print(result)

result = ("college" != "COLLEGE")
print(result)