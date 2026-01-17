from abstract_patterns.a2.pizzas import CheesePizza, GreekPizza, PepperoniPizza, Pizza


def order_pizza():
    pizza = Pizza()
    pizza.prepare()
    pizza.bake()
    pizza.cut()
    pizza.box()
    return pizza
