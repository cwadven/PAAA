from abc import ABC, abstractmethod


class CaffeineBeverage(ABC):
    def prepare_recipe(self):
        self.boil_water()
        self.brew()
        self.pour_in_cup()
        if self.customer_wants_condiments():
            self.add_condiments()

    @abstractmethod
    def brew(self):
        raise NotImplementedError

    @abstractmethod
    def add_condiments(self):
        raise NotImplementedError

    def boil_water(self):
        print("물 끓이는 중")

    def pour_in_cup(self):
        print("컵에 따르는 중")

    def customer_wants_condiments(self):
        answer = input("추가할꺼야? Y/N")
        if answer == "Y":
            return True
        return False
