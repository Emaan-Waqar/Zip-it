# Write a program to return - 
# 1. zipped list from two lists 
# 2. elements of two lists zipped together, but 2nd list in reverse order 
# 3. elements of two lists zipped into a dictionary
#1
li1=[1,2,3,45]
li2=[3,5,6,7]
x= zip(li1,li2)
print(list(x))
#2
li2.reverse()
y= zip(li1,li2)
print(list(y))
#3
x=zip(li1,li2)
print(dict(x))