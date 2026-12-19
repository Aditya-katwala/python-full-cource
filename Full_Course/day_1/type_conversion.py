# int float string boolean

# int -> str
n=5;
n1=str(n);
print(type(n1));

#                   examples

# implicit int->float
a=10;
b=5.0;
c=a+b;
print(c);
print(type(c));

#            explicit

#  integer
d=5.5;
e="21";
print(int(d));
print(type(int(d)));
print(int(e));
print(type(int(e)));

#   float
f=5;
g="5.90";
print(float(f));
print(type(float(f)));
print(float(g));
print(type(float(g)));

#    str
h=100;
i=50.30;
print(str(h));
print(type(str(h)));
print(str(i));
print(type(str(i)));

#   bool
j="a";
k=1;
print(type(bool(j)));
print(type(bool(k)));

#  list
l="Aditya";
print(list(l));
print(type(list(l)));

# tarr->tuple
m=[10,20,30];
print(tuple(m));
print(type(tuple(m)));

#  arr->set
n=[1,2,3,4,5];
print(set(n));
print(type(set(n)));