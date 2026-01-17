from abc import (
    ABC,
    abstractmethod,
)
from abstract_patterns.a2.pizzas_v2 import (
    ChicagoStyleCheesePizza,
    ChicagoStylePepperoniPizza,
    ChicagoStyleClamPizza,
    ChicagoStyleVeggiePizza,
    NYStyleCheesePizza,
    NYStylePepperoniPizza,
    NYStyleClamPizza,
    NYStyleVeggiePizza,
)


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


알고리즘 = 'jwt123123'
정보 = '최건희'
시크릿 = 'abc'

# jwt123123

'{"algo":"jwt123123"}' + '.' +  '{"sub_id":"나나나나"}' + '.' + hash('{"algo":"jwt123123"}{"sub_id":"최건희"}{"secret_code":"abc"}')


secret_code = 'aaaa'

app()
