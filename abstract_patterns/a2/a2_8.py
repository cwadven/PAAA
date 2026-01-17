# PizzaStore 클래스에 진행하면서도 지점의 스타일을 살릴 수 있는 방법이 있다.
# create_pizza 메서드를 PizzaStore 에 다시 넣겠다.
# 하지만 이번에는 그 메서드를 '추상 메서드' 로 선언하고, 지역별 스타일에 맞게
# PizzaStore의 서브클래스를 만들 것이다.
from abc import (
    ABC,
    abstractmethod,
)

from abstract_patterns.a2.pizzas import CheesePizza, VeggiePizza, ChicagoStyleCheesePizza, ChicagoStylePepperoniPizza, \
    ChicagoStyleClamPizza, ChicagoStyleVeggiePizza, NYStyleCheesePizza, NYStylePepperoniPizza, NYStyleClamPizza, \
    NYStyleVeggiePizza


class PizzaStore(ABC):
    def order_pizza(self, pizza_type):
        pizza = self.create_pizza(pizza_type)
        pizza.prepare()
        pizza.bake()
        pizza.cut()
        pizza.box()
        return pizza

    @abstractmethod
    def create_pizza(self, pizza_type):
        raise NotImplementedError("서브클래스에서 구현해야 합니다.")

# PizzaStore 의 order_pizza 메서드에 이미 주문 시스템이 잘 갖춰져 있다.
# 모든 지점에서 이 주문 시스템을 따라 주문이 진행되어야 한다.
# 각 지점마다 달라질 수 있는 것은 피자 스타일 뿐이다.
# 뉴욕 스타일 피자는 빵이 얆고, 시카고 스타일 피자는 빵이 두껍다.

# 달라지는 점은 create_pizza 메서드에 넣고,
# 그 메서드에서 해당 스타일의 피자를 만들도록 할 계획이다.
# 그러니 PizzaStore의 서브 클래스에서 create_pizza 메서드를 구현하겠다.

class ChicagoPizzaStore(PizzaStore):
    def create_pizza(self, pizza_type):
        if pizza_type == 'cheese':
            return ChicagoStyleCheesePizza()
        elif pizza_type == 'pepperoni':
            return ChicagoStylePepperoniPizza()
        elif pizza_type == 'clam':
            return ChicagoStyleClamPizza()
        elif pizza_type == 'veggie':
            return ChicagoStyleVeggiePizza()


class NYPizzaStore(PizzaStore):
    def create_pizza(self, pizza_type):
        if pizza_type == 'cheese':
            return NYStyleCheesePizza()
        elif pizza_type == 'pepperoni':
            return NYStylePepperoniPizza()
        elif pizza_type == 'clam':
            return NYStyleClamPizza()
        elif pizza_type == 'veggie':
            return NYStyleVeggiePizza()


class NYPizzaStore(PizzaStore):
    def create_pizza(self, pizza_type):
        if pizza_type == 'cheese':
            return NYStyleCheesePizza()
        elif pizza_type == 'pepperoni':
            return NYStylePepperoniPizza()
        elif pizza_type == 'clam':
            return NYStyleClamPizza()
        elif pizza_type == 'veggie':
            return NYStyleVeggiePizza()


class NYPizzaStore(PizzaStore):
    def create_pizza(self, pizza_type):
        if pizza_type == 'cheese':
            return NYStyleCheesePizza()
        elif pizza_type == 'pepperoni':
            return NYStylePepperoniPizza()
        elif pizza_type == 'clam':
            return NYStyleClamPizza()
        elif pizza_type == 'veggie':
            return NYStyleVeggiePizza()


OCP = 'Open-Closed Principle'