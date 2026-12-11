#TUPLE

#len()
numbers = (10,20,30,40,50)
print(len(numbers))

#min()
numbers = (45,12,78,23,9)
print(min(numbers))

#max()
numbers = (45,3,26,12,9)
print(max(numbers))

#sum()
marks = (80,90,70,85,75)
total =sum(marks)
print("Total Marks:",total)

#sort()
numbers = (50,10,40,20,30)
result = sorted(numbers)
print(result)

#Enumerate()
students =["Guru","Adhi","Sakthi","Ragava"]
for index, name in enumerate(students):
    print(index,name)
