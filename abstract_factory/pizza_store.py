from pizza import Pizza


class PizzaStore(object):
    def order_pizza(self, item: str) -> Pizza:
        pizza = self.create_pizza(item)
        pizza.prepare()
        pizza.bake()
        pizza.cut()
        pizza.box()
        return pizza
    
    def create_pizza(self, item: str) -> Pizza:
        raise NotImplementedError
