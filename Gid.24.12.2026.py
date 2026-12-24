# class Ata_ene:
#     def init(self, name):
#         self.name = name

#     def eat(self):
#         print(self.name, "тамак жейт")

#     def sleep(self):
#         print(self.name, "уктап жатат")

# class Dog(Ata_ene):
#     def bark(self):
#         print(self.name, "үрүп жатат: Гав-гав!")

# class Cat(Ata_ene):
#     def meow(self):
#         print(self.name, "мяулап жатат: Мяу-мяу!")

# ca1 = Ata_ene("Жаныбар")
# ca2 = Ata_ene("Зарылбек")
# ca1.eat()
# ca2.sleep()
# ca3 = Dog("Ит")
# ca3.bark()
# ca4 = Cat("Мышык")
# ca4.meow()








# class Animal:
#     def init(self, name):
#         self.name = name

#     def ff(self):
#         print("____МААЛЫМАТ____")

#     def eat(self):
#         print(f"{self.name} тамак жейт")

# class Dog(Animal):
#     def bark(self):
#         print(f"{self.name} үрүп жатат: Гав-гав!")

# class Cat(Animal):
#     def meow(self):
#         print(f"{self.name} мяулап жатат: Мяу-мяу!")
    
# va = Animal("Жаныбар")
# va.ff()
# va.eat()
# vaa = Dog("Ит")
# vaa.bark() 
# vo = Cat("Мышык")
# vo.meow()
# print("Конетц!")








# class Vehicle:
#     def move(self):
#         print("Понидельник!")

# class Car(Vehicle):
#     def honk(self):
#         print("вторник!")

# class Motorcycle(Vehicle):
#     def start_engine(self):
#         print("Среда!")

# Gar = Vehicle()
# Gar.move()

# car = Car()
# car.honk()

# For = Motorcycle()
# For.start_engine()











# class Person:

#     def introduce(self):
#         print("      Aдамдын Маалыматы:     ")

# class Student(Person):

#     def study(self,name):
#         self.name = name
#         print("Студенттин аты:", self.name)

# class Teacher(Person):

#     def teach(self,age):
#         self.age = age
#         print("Студенттин жашы:", self.age, "жашта")









# class Person:
#     def __init__(self, name):
#         self.name = name









# class Teacher(Person):
#     def __init__(self, name, subject):
#         super().__init__(name)
#         self.subject = subject


# teacher = Teacher("Айгүл эжей", "Математика")

# print("Учитель:", teacher.name)
# print("Предмет:", teacher.subject)


# print("--------------------")


# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary


# class Manager(Employee):
#     def __init__(self, name, salary, department):
#         super().__init__(name, salary)
#         self.department = department


# manager = Manager("Бакыт", 75000, "IT бөлүмү")

# print("Сотрудник:", manager.name)
# print("Зарплата:", manager.salary)
# print("Отдел:", manager.department)



name = input("Атыны жаз: ")
age = int(input("Жашыны жаз: "))
print("Атын!",name)
print("Жашын",age)






