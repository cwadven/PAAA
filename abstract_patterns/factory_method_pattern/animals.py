from abc import (
    ABC,
    abstractmethod,
)


class Animal(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def move(self):
        raise NotImplementedError


class Dog(Animal):
    def move(self):
        self.run()

    def run(self):
        print(f"{self.name} is running.")


class Cat(Animal):
    def move(self):
        self.run()

    def run(self):
        print(f"{self.name} is running.")


class SuperDog(Dog):
    def move(self):
        self.fly()

    def fly(self):
        print(f"{self.name} is flying.")


class SuperCat(Cat):
    def move(self):
        self.fly()

    def fly(self):
        print(f"{self.name} is flying.")
