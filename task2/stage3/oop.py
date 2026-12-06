# Object-Oriented Programming

class Student:

    def __init__(self, name, course):
        self.name = name
        self.course = course

    def display_details(self):
        print("Name:", self.name)
        print("Course:", self.course)


student1 = Student("Divyanshu", "B.Tech CSE AI & ML")

student1.display_details()