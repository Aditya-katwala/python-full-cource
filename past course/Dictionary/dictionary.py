# student = {
#     "name":"Aditya",
#     "subjects":["python","c","c++"],
#     "marks":(98,75,84),
#     "grade":"A",
#     "city":"surat",
# }
# print(type(student))
# print(student["name"])
# print(student["subjects"])
# print(student["marks"])
# print(student["grade"])
# print(student["city"])

# student["name"]="shradha"
# print(student)

# # null dictionary
# emp = {}
# emp["name"] = "aditya"
# emp["salary"] = 500000
# print(emp)



#nested
stu ={
    "name":"Aditya Katwala",
    "sem":4,
    "subjects":{
        "python":96,
        "c++":91
    }
}
# print(stu)
# print(stu["name"])
# print(stu["subjects"])


# methods
# print keys
print(stu.keys())

#list of dictionary
print(list(stu.keys()))

#get values
print(stu.values())

#items
print(stu.items())

#access element
pairs = list(stu.items())
print(pairs[0])

#get value
print(stu["name"])
print(stu.get("name"))

# update
stu.update({"name":"suresh katwala"})
print(stu)