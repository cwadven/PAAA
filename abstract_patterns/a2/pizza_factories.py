from abstract_patterns.a2.pizzas import (
    CheesePizza,
    PepperoniPizza,
    ClamPizza,
    VeggiePizza,
    NYStyleCheesePizza,
    NYStylePepperoniPizza,
    NYStyleClamPizza,
    NYStyleVeggiePizza,
    ChicagoStyleCheesePizza,
    ChicagoStylePepperoniPizza,
    ChicagoStyleClamPizza,
    ChicagoStyleVeggiePizza,
)


class SimplePizzaFactory:
    def create_pizza(self, pizza_type):
        if pizza_type == 'cheese':
            return CheesePizza()
        elif pizza_type == 'pepperoni':
            return PepperoniPizza()
        elif pizza_type == 'clam':
            return ClamPizza()
        elif pizza_type == 'veggie':
            return VeggiePizza()


class NYPizzaFactory(SimplePizzaFactory):
    def create_pizza(self, pizza_type):
        if pizza_type == 'cheese':
            return NYStyleCheesePizza()
        elif pizza_type == 'pepperoni':
            return NYStylePepperoniPizza()
        elif pizza_type == 'clam':
            return NYStyleClamPizza()
        elif pizza_type == 'veggie':
            return NYStyleVeggiePizza()


class ChicagoPizzaFactory(SimplePizzaFactory):
    def create_pizza(self, pizza_type):
        if pizza_type == 'cheese':
            return ChicagoStyleCheesePizza()
        elif pizza_type == 'pepperoni':
            return ChicagoStylePepperoniPizza()
        elif pizza_type == 'clam':
            return ChicagoStyleClamPizza()
        elif pizza_type == 'veggie':
            return ChicagoStyleVeggiePizza()
