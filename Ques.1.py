"""Q1. Create a class Employee with: (3 Marks)
• Private variable __salary = 50000
• Method increment() → salary += 10000
• Method deduct() → salary -= 5000
• Method get_salary() → print salary
Create 2 objects and call all methods on both.
"""

class Employee:
    __salary = 50000

    def increment(self):
        self.__salary += 10000
    def deduct(self):
        self.__salary -= 5000
    def get_salary(self):
        print(f"Salary of the employee is {self.__salary}")

salary = Employee()
salary.increment()
salary.deduct()
salary.get_salary()

sal = Employee()
sal.increment()
sal.deduct()
sal.get_salary()