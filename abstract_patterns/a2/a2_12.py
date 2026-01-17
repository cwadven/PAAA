# 팩토리를 사용하지 않으면 심하게 의존적인 Pizza Store
from abstract_patterns.a2.pizzas import NYStyleCheesePizza, ChicagoStyleCheesePizza, ChicagoStyleVeggiePizza, \
    ChicagoStyleClamPizza, ChicagoStylePepperoniPizza, NYStyleVeggiePizza, NYStyleClamPizza, NYStylePepperoniPizza

# 캘리포니아 피자가 추가 된다면 의존되는 Class 피자 개수는?
class DependentPizzaStore:
    def create_pizza(self, style, type):
        pizza = None

        if style == 'NY':
            if type == 'cheese':
                pizza = NYStyleCheesePizza()
            elif type == 'pepperoni':
                pizza = NYStylePepperoniPizza()
            elif type == 'clam':
                pizza = NYStyleClamPizza()
            elif type == 'veggie':
                pizza = NYStyleVeggiePizza()
        elif style == 'Chicago':
            if type == 'cheese':
                pizza = ChicagoStyleCheesePizza()
            elif type == 'pepperoni':
                pizza = ChicagoStylePepperoniPizza()
            elif type == 'clam':
                pizza = ChicagoStyleClamPizza()
            elif type == 'veggie':
                pizza = ChicagoStyleVeggiePizza()
        else:
            print('Invalid style')
            return None

        pizza.prepare()
        pizza.bake()
        pizza.cut()
        pizza.box()

        return pizza
