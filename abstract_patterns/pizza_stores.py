class PizzaStore(object):
    def __init__(self, factory):
        self.factory = factory

    def order_pizza(self, size):
        pizza = self.factory.create_pizza(size)
        pizza.prepare()
        pizza.bake()
        pizza.cut()
        pizza.box()
        return pizza
