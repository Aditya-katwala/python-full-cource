# print statement
print("Namaste YT, We are learning Python");
 
# comments            // called single line comment
"""my name is aditya   [ called Doc string ]
and
i am learning python from sheriyansh school coding"""

# variable
name="Aditya";
age=20;
print(name);
print(age);


#data_types
number=10;
print(type(number)); # integer
balance=99.99;
print(type(balance)); # float
name="Python";
print(type(name)); # str
isPass=True;
print(type(isPass)); #bool
#complex datatype( imaginary datatype )
v=34j;
print(type(v));

#string => takes extra space beacuse A=64
print(ord("A"));  # convert character into unique byte code
print(chr(65));   # convert byte code into character
name="Sher";
print(name[0]);  # access string character

# slicing
fullname="Sher coding";
print(fullname[0:4:1]); #start:end:step
print(fullname[5:11:1]);