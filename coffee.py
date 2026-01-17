from caffeine_beverage import CaffeineBeverage


class Coffee(CaffeineBeverage):
    def brew(self):
        print("필터로 커피를 우려내는 중")

    def add_condiments(self):
        print("설탕과 우유를 추가하는 중")
