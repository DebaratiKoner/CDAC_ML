class Person:

    def __init__(self, name, age, city):

        self.name = name
        self.age = age
        self.city = city

    def show(self):

        print("Name:", self.name)
        print("Age:", self.age)
        print("City:", self.city)