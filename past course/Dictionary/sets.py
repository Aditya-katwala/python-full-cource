# set is mutable
# set's elements are not mutable; immutable
collection = {1, 2, 2, 3, 4, "Hello", "buddy", "buddy"}
print(type(collection))
print(collection)
print(len(collection))

#create empty set
# empty = {} -> this is empty dictiory not empty set
empty = set()
print(empty)

# methods
# add
empty.add(101)
empty.add("Aditya")
empty.add(3.14)
print(empty)

# remove
empty.remove(3.14)
print(empty)
print(len(empty))

#clear
empty.clear()
print(len(empty))

#pop
emp = {"emp1","Aditya",19,19,50000}
print(emp)
print(emp.pop()) # randomly pop value

# union method
set1 ={1, 2, 3}
set2 ={3, 4, 5}
print(set1.union(set2))
# intersaction method
print(set1.intersection(set2))