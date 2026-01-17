from abc import (
    ABC,
    abstractmethod,
)
from typing import Optional

from abstract_patterns.factory_method_pattern.animals import Animal, Dog, Cat, SuperDog, SuperCat


class AnimalFactory(ABC):
    def perform_create_animal(self, animal_type: str) -> Optional[Animal]:
        return self.create_animal(animal_type)

    @abstractmethod
    def create_animal(self, animal_type) -> Optional[Animal]:
        raise NotImplementedError


class NormalAnimalFactory(AnimalFactory):
    def create_animal(self, animal_type: str) -> Optional[Animal]:
        if animal_type == 'dog':
            return Dog('Normal Dog')
        elif animal_type == 'cat':
            return Cat('Normal Cat')


class SuperAnimalFactory(AnimalFactory):
    def create_animal(self, animal_type: str) -> Optional[Animal]:
        if animal_type == 'dog':
            return SuperDog('Super Dog')
        elif animal_type == 'cat':
            return SuperCat('Super Cat')
