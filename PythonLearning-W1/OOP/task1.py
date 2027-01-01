class Animal:
    def __init__(self, name):
        self.name = name
    def make_sound(self):
        print("Animal makes sounds")    

class Dog(Animal):
    def __init__(self,name,breed):
        super().__init__(name)
        self.breed = breed
    def make_sound(self):
        print("Dog barks")

Dog1 = Dog("Kukur","123")
Dog1.make_sound()
print(Dog1.name)
print(Dog1.breed)