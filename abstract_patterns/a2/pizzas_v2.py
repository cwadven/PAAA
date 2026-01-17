from abc import ABC
from typing import List


class Pizza(ABC):
    name: str = None
    dough: str = None
    sauce: str = None
    toppings: List[str] = []

    def prepare(self):
        print(f"준비 중: {self.name}")
        print(f"도우를 돌리는 중...")
        print(f"소스를 뿌리는 중...")
        print(f"토핑을 올리는 중:")
        for topping in self.toppings:
            print(f"- {topping}")

    def bake(self):
        print("175도에서 25분 간 굽기")

    def cut(self):
        print("파자를 사선으로 자르기")

    def box(self):
        print("상자에 피자 담기")


class CheesePizza(Pizza):
    def __init__(self):
        self.name = "Cheese Pizza"
        self.dough = "Regular Crust"
        self.sauce = "Marinara Sauce"
        self.toppings.append("Shredded Mozzarella")


class NYStyleCheesePizza(Pizza):
    def __init__(self):
        self.name = "뉴욕 스타일 소스와 치즈 피자"
        self.dough = "씬 크러스트 도우"
        self.sauce = "마리나라 소스"
        self.toppings.append("잘게 썬 레지아노 치즈")


class ChicagoStyleCheesePizza(Pizza):
    def __init__(self):
        self.name = "시카고 스타일 딥 디쉬 치즈 피자"
        self.dough = "아주 두꺼운 크러스트 도우"
        self.sauce = "플럼토마토 소스"
        self.toppings.append("잘게 조각낸 모짜렐라 치즈")

    def cut(self):
        print("네모난 모양으로 피자 자르기")


class PepperoniPizza(Pizza):
    pass

class NYStylePepperoniPizza(Pizza):
    pass

class ChicagoStylePepperoniPizza(Pizza):
    pass

class ClamPizza(Pizza):
    pass

class NYStyleClamPizza(Pizza):
    pass

class ChicagoStyleClamPizza(Pizza):
    pass

class VeggiePizza(Pizza):
    pass

class NYStyleVeggiePizza(Pizza):
    pass

class ChicagoStyleVeggiePizza(Pizza):
    pass
