from abc import (
    ABC,
    abstractmethod,
)


class Pizza(ABC):
    name: str
    dough: Dough
    sauce: Sauce
    cheese: Cheese
    veggies: list[Veggies]
    pepperoni: Pepperoni
    clam: Clam

    @abstractmethod
    def prepare(self) -> None:
        raise NotImplementedError

    def bake(self):
        print("175도에서 25분 간 굽기")

    def cut(self):
        print("피자를 사선으로 자르기")

    def box(self):
        print("상자에 피자 담기")

    def set_name(self, name: str):
        self.name = name

    def get_name(self) -> str:
        return self.name
    