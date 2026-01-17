from caffeine_beverage import CaffeineBeverage


class Tea(CaffeineBeverage):
    def brew(self):
        print("찻잎을 우려내는 중")

    def add_condiments(self):
        print("레몬을 추가하는 중")
