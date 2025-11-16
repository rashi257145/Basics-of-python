# DAY 1

# x= txt.center(20)
#  x=world
#  x = txt.captialise()
# >>>World
# >>> x = txt.center(20)
# >>> print(x)
#        world
# >>>
# >>> a = "abcdeeedee"
# >>> x=a.count("e")
# >>> print(x)
# 5
# >>>
# >>> x=a.isalnum()
# >>> print(x)
# True
# >>> y=a.islower()
# >>> print(x)
# True
# >>> b="ABcdEfCC"
# >>> z=b.islower()
# >>> print(z)
# False
# >>> c=b.isupper()
# >>> print()

# >>> print(b)
# ABcdEfCC
# >>> print(c)
# False
# >>>
# >>>
# >>>
# >>>
# >>>
# >>> print(7 > 4)
# True
# >>>
# >>>
# >>> x=10
# >>> y=3
# >>> print(x**y)
# 1000
# >>> #arthmetic operators
# # + , -, *, /, %,//, **
# >>>
# >>> print(x//y)
# 3
# >>> print(x%y)
# 1
# >>> print(x*y)
# 30
# >>> print(x/y)
# 3.3333333333333335
# >>> print(x-y)
# 7
# >>>
# >>> # assignment operators
# >>> # =, +=,-=, ,/=,%=,//=,=
# >>> a=12
# >>> a+=5
# >>> print(a)
# 17
# >>> a-=5
# >>> print(a)
# 12
 
# >>> # x = txt.captialise()
# >>>
# >>> x = txt.center(20)
# >>> print(x)
#        world
# >>>
# >>> a = "abcdeeedee"
# >>> x=a.count("e")
# >>> print(x)
# 5
# >>>
# >>> x=a.isalnum()
# >>> print(x)
# True
# >>> y=a.islower()
# >>> print(x)
# True
# >>> b="ABcdEfCC"
# >>> z=b.islower()
# >>> print(z)
# False
# >>> c=b.isupper()
# >>> print()

# >>> print(b)
# ABcdEfCC
# >>> print(c)
# False
# >>>
# >>>
# >>>
# >>>
# >>>
# >>> print(7 > 4)
# True
# >>>
# >>>
# >>> x=10
# >>> y=3
# >>> print(x**y)
# 1000
# >>> # + , -, *, /, %,//, **
# >>>
# >>> print(x//y)
# 3
# >>> print(x%y)
# 1
# >>> print(x*y)
# 30
# >>> print(x/y)
# 3.3333333333333335
# >>> print(x-y)
# 7
# >>>
# >>> # assignment operators
# >>> # =, +=,-=, ,/=,%=,//=,=
# >>> a=12
# >>> a+=5
# >>> print(a)
# 17
# >>> a-=5
# >>> print(a)
# 12
# >>> a/=5
# >>> print(a)
# 2.4
# >>> a%=5
# >>> print(a)
# 2.4
# >>> a//=5
# >>> print(a)
# 0.0
# >>> a**=5
# >>> print(a)
# 0.0
# >>> a%=4
# >>> print(a)
# 0.0
# >>> a/=4
# >>> print(a)
# 0.0
# >>>
# >>> print(12>13)
# False
# >>> print(12>=13)
# False
# >>> print(15>=13)
# True
# >>> print(12!=13)
# True
# >>> print( 12<=13)
# True
# >>>
# >>> x=15
# >>> print(10<x<20)
# True
# >>>
# >>> #logical opeators used to combine statements and,or, not
# >>>
# >>> x=40
# >>> print(x<20 and x>30)
# False
# >>> print(x<50 and x>43)
# False
# >>> print(x<50 and x>20)
# True
# >>> print(not(x<20 or x>30))
# False
# >>> print(not(x<20 and x>30))
# True
# >>>  # bitwise operators : used to compare binary numbers
# >>> # &,|,^,~,<<,>>
# >>> x=6
# >>> y=3
# >>> print(x&y)
# 2
# >>> print(x|y)
# 7
# >>>
# >>> print(x^y)
# 5
# >>> print(~x)
# -7
# >>>
age = 19
if age >=18:
    print("You are eligible to vote") 
else:
    print("you are not eligible to vote")
    #2nd task (grading system)
# write the code on grading system
#where if the grade is greater than or equal to 35 then grade is C
# if the grade is greater than or equal to 65 then grade is B    
# grade is greater than 80 then grade is A
#grade is greater than 95 then grade is A++
#else fail


#grade = int(input("enter your grade :"))
# if grade>=95:
    #print("grade A++")
# elif grade>=80:
    #print("grade A")
#elif grade>=65:
    #print("grade B")
# elif grade>=35:
    #print("grade C")
#else:
    #print("fail")

    #List : are used to store the multiple values in the single variable

    # a=["rachit","sonu","shalini"]
    # print(len(a))
    

    #tuples: are used to store the multiple values in the single variable but tuples are immutable
#     a=("rachit",1,true)
#     print(type(a))


# #sets: are used to store the multiple values in the single variable but sets are unordered and unindexed
# a={1,2,3,4,5,"rachit"}
# print(type(a))

# #dictionary: are used to store the multiple values in the single variable in key :value pair
# a={1:"rachit",2:"sonu",3:"shalini"} 
# print(a[2])


# #loops:
# #while loop:
# i=1
# while i<8:
#   i+=1
#   print(i)

# count = 5
#while count >0:
   #if count %2==0:
   # else:
      #print(f"{count} is odd")
    #count-=1
   

   #for loop:
#    num=[1,2,3,4,5,6,7,8]
       

#create a code for multi student grade system where you have to take input from user for 5 students and print their grades according to the grading system mentioned above

# students_marks={"rachit": 62, "vaishnavi": 75, "raj": 83, "amit": 23, "priya": 35,"ankit": 88}
# for student, marks in students_marks.items():
#   if marks >= 90:
#    grade = 'A+'
#   elif marks >= 80:
#    grade ='A'
#   elif marks >= 70:
#    grade = 'B'
#   elif marks >= 60:
#    grade = 'C'
#   elif marks >= 50:
#    grade ='C'
#   else:
#    grade = 'F'
#   print(f"{student} scored {marks} and grade {grade}.")   


# def abc():
#     print("hello world")
# abc()    


# def abc(name):
#     print(f"My name is {name}")
# abc("rachit") 


# def abc(name,age):
#     print(f"My name is {name} and my age is {age}") 
# abc("rachit",19)    


# def square(num):
#     return num*num
# result = square(5)
# print("square is", result)  


# def add(num1,num2):
#     return num1+num2
# result = add(5,10)
# print("addition is", result)

# def subtract(num1,num2):
#     return num1-num2
# result = subtract(10,5)
# print("subtraction is", result)

# def multiply(num1,num2):
#     return num1*num2
# result = multiply(5,10)
# print("multiplication is", result)

# def divide(num1,num2):
#     return num1/num2
# result = divide(10,5)
# print("division is", result)

# def modulus(num1,num2):
#     return num1%num2
# result = modulus(10,3)
# print("modulus is", result) 

# def exponent(num1,num2):
#     return num1**num2
# result = exponent(2,3)
# print("exponent is", result)    

# def add(num1,num2),subtract(num1,num2),multiply(num1,num2),divide(num1,num2),modulus(num1,num2),exponent(num1,num2):
#     return num1+num2,num1-num2,num1*num2,num1/num2,num1%num2,num1**num2
# result = add(5,10),subtract(10,5),multiply(5,10),divide(10,5),modulus(10,3),exponent(2,3)
# print("addition,subtraction,multiplication,division,modulus,exponent is", result)   

#task 
#write a python code on book system 
#make a  function and store the data in dictionary atleast five books
#user call the number of the book and that book need to display
#hint :
#use if number (Number of book) in book and that book need to be display
         #print(books[number])
# def book_system():
#     books= { 1: "the lord of king",2: "harry potter",3: "pride and prejuidice", 4: "1984"}
    
#     number = int(input("enter the book number :"))

#     if number in books:
#         print(f"you selected  : {books[number]}")
#     else:
#         print("book not found")
# book_system()  




# def greet(name):
#     return f"my name is {name}"

# import person
# print(person.greet("rachit"))




# import g
# print(g.greet("rachit"))

# import random

# print("random number between 1-10 :", random.randint(1,10))
# colors = ["red", "blue","green"]
# print("random color :", random.choice(colors))

# import datetime

# today = datetime.date.today()
# print("today's date:", today)

# now= datetime.datetime.now()
# print("current time:",now)

# import sys

# print("python version:",sys.version)
# print("platform:",sys.platform)


# import math

# print("power of2'3:", pow(2,3))
# print("square root of 25:",math.sqrt(25))
# print("value of pi:",math.pi)
# print("ceil of 4.3:", math.ceil(4.3))
# print("floor of 4.8 :" ,math.floor(4.8))
# print("factorial of 5:",math.factorial(5))
# print("gcd of 12 and 15:",math.gcd(12,15))
# print("sin of 90 degrees:",math.sin(math.radians(90)))
# print("cos of 0 degrees:",math.cos(math.radians(0)))
# print("tan of 45 degrees:",math.tan(math.radians(45))) 
# print("log of 1000 base 10:",math.log10(1000))
# print("log of 16 base 2:",math.log2(16))  
# print("exponential of 2:",math.exp(2))


#task 
# create a function take random value using random module
# check of the value is postitive or negative and print it 
# check if the value is divisble with 5 or not and print it 
# check if the number is even or odd

# import random
# a=random.randint(-100,100)
# if  a>0:
#     print("a is positive")
# else:
#     print("a is negative")   

# if a%5==0:
#     print("a is divisible with 5")
# else:
#     print("a is not divisible")     

# if a%2==0:
#     print("a is even")
# else:
#     print("a is odd")


#oops - object oreinted programming system
# class- blueprint for creating objects , sirf structure  dete h
#   object- instance of class    , like a real thing made from the blueprint.      
#                   
# class calculator:
#   def add(self,a,b):
#      return a+b
# # create object outside the class
# calc=calculator()
# print(calc.add(5,3))   
# 
# 
# _init_ - known as a constructor . and the first parameter is always self. it is a predefined
# it is used to initialize the attributes of the class 
# constructor - jo apne ap run hojata h.return krne ki jrurt nhi hoti.             

# class abc:
#     def init(self,name,age):
#         self.name=name
#         self.age=age

#     p1 = abc("Rachit",23)   
#     print(p1.name)
#     print(p1.age)

# class Person:
#     def __init_(self, name, age):
#      self.name = name
#      self.age = age  

# def greet(self):
#     print(f"hello my name is {self.name} and my age is {self.age}")
# result=Person("rachit",23)
# result.greet()  


# def _init_(self,name ,age):
#     self.name=name # attribute
#     self.age=age # attribute

# p1=abc("rachit",23)
# print(p1.name,p1.age)


# #create class named as rectangle
# #there is attribute in its length and width
# #there is method named as area which return area of rectangle
# #get input from user for a and b
#hint: area= length * width
#return area
#l= float(input("enter length:"))
#b= float(input("enter width:"))
# class Rectangle:
#     def _init_(self, length, width):
#         self.length = length
#         self.width = width

#     def area(self):
#         return self.length * self.width
# length = float(input("Enter the length of the rectangle: "))
# width = float(input("Enter the width of the rectangle: "))
# rect = Rectangle(length, width)
# print("Area of the rectangle:", rect.area())


# # class
# class car:
#     def _init_(self,brand,color):
#         self.brand=brand #attribute
#         self.color=color # attribute

#     def drive(self): #method
#         print(f"{self.color} {self.brand} is driving")

# # object
# car1= car("BMW","Black")
# car2= car("Tesla","white")

# car1.drive()
# car2.drive()



# Four pillars of OOPS

# 1. Encapsulation - binding data and methods together (for data protection) it is used to restrict access to certain components
# '' it is used for privacy

# class person:
#     def _init_(self,name,age):
#         self.name=name 
#         self.__age=age    #private attribute
# p1= person("kanishka",23)
  
# print(p1.name)
# # print(p1.age)  # it will give error because age is private attribute
# print(p1.person_age) # it will give age using name mangling
    


# 2. Inheritance - child class gets properties of parent class

# class Animal:
#     def speak(self):
#         print("Animal speaks") 

# class Dog(Animal): # dog  inerit animal
#     def speak(self):
#         print("Dog barks")
# dog= Dog()
# dog.speak()  # it will call dog speak method                


# 3. Polymorphism -  same function name , different behavior (many forms)

# class Cat:
#     def sound(self):
#         return "meow"

# class Dog:
#     def sound(self):
#         return "bark"  
# class Cow:
#     def sound(self):
#         return "moo"
# class Lion:
#     def sound(self):
#         return "roar"                  
    
# #polymorphism in action
# for animal in [Cat(), Dog(), Cow(), Lion()]:
#   print(animal.sound()) 


# class Animal:
#     def speak(self):
#         print("Animal make different sounds")

# class Dog(Animal):
#     def speak(self):
#         print("Dog barks")

# class Cat(Animal):
#     def speak(self):
#         print("Cat meows")
# for animal in [Dog(), Cat()]:
#     animal.speak()

    


# 4. Abstraction - hiding complex implementation details and showing only the necessary parts ( hiding details showing only neccessary details)

#(We use abc module - abstract base class)   
#ABC- abstract base class 

# from abc import ABC, abstractmethod 

# class vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass

#     class Car(vehicle):
#         def start(self):
#             print("Car started")

#     class Bike(vehicle):
#         def start(self):
#             print("Bike started")   
#     vehicles= [Car(), Bike()]
#     for v in vehicles:
#         v.start()                




# INTRODUCTION TO PANDAS
# pandas is a python library used for data manipulation and analysis. It provides data structures like Series and DataFrame to handle and analyze structured data efficiently.        
# why use?
# working with raw python structures like lists and dictionaries can be cumbersome and inefficient for data analysis tasks. Pandas provides powerful tools to handle, manipulate, and analyze data with ease.
 
# import pandas as pd
# data = [10,20,30,40]
# s=pd.Series(data)
# print(s)    



# import pandas as pd
# data = {
#     'Name': ['Alice', 'Bob', 'Charlie'],
#     'Age': [25, 30, 35],
#     'City': ['New York', 'Los Angeles', 'Chicago']
# }

# df = pd.DataFrame(data)
# print(df)
# print(pd._version_)


# # series 

# import pandas as pd 
# a = [1,7,2]
# myvar = pd.Series(a)
# myvar = pd.Series(a,index=["x","y","z"])
# print(myvar["y"])

# print(myvar)

# import pandas as pd
# calories = {"day1":420,"day2":380,"day3":390}
# myvar = pd.Series(calories)
# print(myvar)


# import pandas as pd

# df = pd.read_csv('data.csv')
# print(df.head())         # Display the first few rows of the DataFrame
# print(df.describe())     # Get summary statistics of the DataFrame
# print(df.tail())         # Display the last few rows of the DataFrame
# print(df.info())         # Get information about the DataFrame
# print(df['ColumnName'])  # Access a specific column
# print(df.iloc[0])        # Access the first row 

# Q1 Create a pandas series from a dictionary
# {"Maths":90,"Science":85,"English":78}
#    print the series
#    access the marks of science from the series
#    show its.dtype and .shape
# 
# import pandas as pd
# marks = {"Maths":90,"Science":85,"English":78}   
# myvar = pd.Series(marks)
# print(myvar)    
# print("Marks in Science:", myvar["Science"])
# print("Data type:", myvar.dtype)
# print("Shape:", myvar.shape)

 
# DAY 5 

# SQL - Structured query language


# DBMS - Database management system

# definition -
# 1.	it is used in like college we have many students personal information that is stored in database
# 2.	in database if we are beginners then we works for sql
# 3.	data stored in two forms - first is tabular form , joson is second form


# ⦁	 database management system (DBMS) is a software system for creating and managing databases. A DBMS enables end users to create, protect, read, update and delete data in a database. It also manages security, data integrity and concurrency for databases.

# The most prevalent type of data management platform, the DBMS essentially serves as an interface between databases and users or application programs, ensuring that data is consistently organized and remains easily accessible.

# ⦁	  DATABASE - A database is an organized collection of structured information, or data, typically stored electronically in a computer system. A database is usually controlled by a database management system (DBMS). Together, the data and the DBMS, along with the applications that are associated with them, are referred to as a database system, often shortened to just database.

# QUERY -
# CREATE DATABASE SCHOOL;
# USE SCHOOL;


# CREATE TABLE STUDENTS(
# studentID varchar(100), Age int, City varchar(100);

# insert into  students values(("rachit",18,"delhi"), ("ritik",12,"delhi"));


# create table company(brand varchar(100), id int, name varchar(100));

# create-
# varchar-
# table-

# primary key - has a column which show unique details
# if the data is not unique it will show error

 # PERSONAL INFORMATION TABLE

# ⦁	CREATE TABLE Personalinfo (
#     Name varchar(100),
#     Age int,
#     location varchar(100)
# );

# insert into personalinfo values("kanishka", 18 , "delhi");
# insert into personalinfo values("Rashi",19, "bhiwani");
# insert into personalinfo values("palak", 18, "punjab");
# insert into personalinfo values("nancy",18, "gurgaon");
# insert into personalinfo values("anjali sharma",19,"panipat");
# insert into personalinfo values("anjali saini",18, "bhewari");
# insert into personalinfo values("aditi",21,"vanarasi");

# select* from personalinfo;
# desc personalinfo;
# select name from personalinfo;
# select location from personalinfo;

# select name from personalinfo where location = "delhi";
# select name from personalinfo where age = 18;


# update personalinfo set name = "pooja" where location = "delhi";
# select* from personalinfo;

#delete from personalinfo where name = "aditi";
#select*from personalinfo;

#select*from personalinfo where emp_id >=002 and emp_id <=005;

#select*from personalinfo where not emp_id >=003;

#select*from personalinfo where emp_id >=002 or emp_id <=005;

#select*from personalinfo where not age = 18;

#select*from personalinfo where name like 'a%';

#select*from personalinfo where name like '_o%';

#select*from personalinfo order by name;

#select*from personalinfo order by name desc;

#select*from personalinfo limit 4;




# # EMPLOYEE TABLE

# CREATE TABLE EMPLOYEE (
#   empId INTEGER PRIMARY KEY,
#   name TEXT NOT NULL,
#   dept TEXT NOT NULL
# );


# INSERT INTO EMPLOYEE VALUES (0001, 'Clark', 'Sales');
# INSERT INTO EMPLOYEE VALUES (0002, 'Dave', 'Accounting');
# INSERT INTO EMPLOYEE VALUES (0003, 'Ava', 'Sales');
# INSERT INTO EMPLOYEE VALUES(0004, 'Rachit', 'student');
# INSERT INTO EMPLOYEE VALUES(0005, 'Abhay', 'Accounting');



# select*from EMPLOYEE where name like 'A%';

# select*from EMPLOYEE where name like '_a%';

# select*from EMPLOYEE order by name;

# select*from EMPLOYEE order by name desc;

# select*from EMPLOYEE limit 4;

# select count(*), avg(empId), max(empId), min(empId) from EMPLOYEE;



# ⦁	SET - changes and update the value

# ⦁	DDL - (Data definition language) - to change the structure of data
# 1.	create
# 2.	Alter - to change in the existing table
# 3.	Drop - remove the DB
# 4.	truncate - remove the table


# DML- (Data manipulation language) - to change the data
# 1.	Select - use in output
# 2.	update - use to update or change the value of some specific in row
# 3.	insert - use to add values
# 4.	delete - use to remove
