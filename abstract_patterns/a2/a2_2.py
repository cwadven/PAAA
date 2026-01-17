from abstract_patterns.a2.pizzas import CheesePizza, GreekPizza, PepperoniPizza


# 피자 종류가 하나만 있는 건 아니다.
# 그래서 올바른 피자 종류를 고르고 그에 맞게
# 피자를 만드는 코드도 필요하다.

def order_pizza(pizza_type):
    pizza = None
    if pizza_type == "cheese":
        pizza = CheesePizza()
    elif pizza_type == "greek":
        pizza = GreekPizza()
    elif pizza_type == "pepperoni":
        pizza = PepperoniPizza()
    pizza.prepare()
    pizza.bake()
    pizza.cut()
    pizza.box()
    return pizza
