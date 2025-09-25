# List 
fruits = ['apple', 'banana', 'mango']
print(fruits)


# Adding an element
fruits = ['apple','banana','mango',]
fruits.append('orange')
print(fruits)


# Remove an element from the list
fruits = ['apple','banana','mango','grapes']
fruits.remove('banana')
print(fruits)


# Changing an element
fruits = ['apple','banana','mango','orange']
fruits[1]='grapes'
print(fruits)


# Access elements from a list
fruits = ['apple','banana','mango','grapes','orange']
print(fruits[0]) # first fruit
print(fruits[-1])# last fruit


# Sort the list
numbers = [5,2,9,1,7]
numbers.sort()
print(numbers)


# TUPLE

Dimensions = (10,20,30)
print(Dimensions)


colors = ('red','blue','green','black','white')
print(colors)


# Access elements in a tuple
colors = ('red','blue','green','yellow','black')
print(colors[0])# first color
print(colors[-1])# last color


# Changing the elements in a tuple
colors = ('red','blue','green')
colors[0]='pink'
print(colors)


# Check if an element is present
fruits = ['apple','banana','mango','grapes']
if'grapes' in fruits:
    print("Grapes are in the list")
else:
    print("Grapes are not in the list")


# tuple question

fruits = ('apple','banana','mango')
if'mango' in fruits:
    print("mango is in the list")
else:
    print("mango is not in the list")


# tuple slicingfruits
fruits = ('apple','banana','mango','grapes','orange')
print(fruits[1:3])

fruits = ('apple','banana','mango','grapes','orange')
print(fruits[:3])

# slice from index 2 to end
fruits = ('apple','banana','mango','grapes','orange')
print(fruits[2:])

# every second element
fruits = ('apple','banana','mango','grapes','orange')
print(fruits[::2])


# reverse tuple
fruits = ('apple','banana','mango','grapes','orange')
print(fruits[::-1])

fruits = ('apple','banana','mango','grapes','orange')
print(fruits[0])
print(fruits[2])
print(fruits[-1])
print(fruits[-2])

# COUNT METHOD
numbers = (1,2,3,2,1,2)
count_2 = numbers.count(2)
print(count_2)


# INDEX METHOD
fruits = ('apple','banana','mango','apple')
index_apple = fruits.index('apple')
print(index_apple)



# SET
unique_numbers = {1,2,3,4,2,1}
print(unique_numbers)

# adding numbers
unique_numbers = {1,2,3,4,2,1}
unique_numbers.add(5)
print(unique_numbers)

# removing an element
unique_numbers = {1,2,3,4,2,1}
unique_numbers.remove(2)
print(unique_numbers)


# DICTIONARY
student = {
'name':'john',
'age':'20',
'grade':'A',
}
print(student)

# Access value by key
student = {
'name':'john',
'age':'20',
'grade':'A',
}
print(student['name'])

# add new key value
student = {
'name':'john',
'age':'20',
'grade':'A',
}
student['course'] = 'CS'
print(student)


