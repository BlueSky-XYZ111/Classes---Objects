class Dog:
    species = "Canis Familiaris" #class attribute

    def __init__(self,name,age):

        self.name = name
        self.age = age
    
    def bark(self):
        return f"{self.name} is barking !"
    
# creating objects (instances)
dog1 = Dog("Max" , 5)
dog2 = Dog("Sam" , 10)

#accessing attributes
print(dog1.name)
print(dog2.age)
print(Dog.species)
print(dog1.species)

print(dog1.bark())

class Car:
    def __init__(self,brand,model):

        self.brand = brand
        self.model = model

car1 = Car("BMW" , "Model 10000")

print(car1.model)
print(car1.brand)

class Employee:
    company = "Google"
    def __init__(self,name,role):

        self.name = name
        self.role = role
    
emp1 = Employee("Alien", "Manager")
emp2 = Employee("Sundar Pichai", "CEO")

print(emp1.name)
print(emp2.role)

print(Employee.company)
print(emp1.company)

class Employee:
    company = "TechCorp"
    def __init__(self,name,salary):

        self.name = name
        self.salary = salary

    def display_info(self):
     print(f"Name: {self.name} , Company: {Employee.company} , Salary: {self.salary}")

    @classmethod
    def change_company(cls , new_comp):
        cls.company = new_comp

emp1 = Employee("Alien", 10000000)
emp2 = Employee("Max", 1000000)

emp1.display_info()

Employee.change_company("Microsoft")

emp1.display_info()
emp2.display_info()


