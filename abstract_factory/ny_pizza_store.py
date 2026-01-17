from cheeze_pizza import CheesePizza
from clam_pizza import ClamPizza
from ny_pizza_ingredient_factory import NYPizzaIngredientFactory
from pizza import Pizza
from pizza_store import PizzaStore


class NYPizzaStore(PizzaStore):
    def create_pizza(self, item: str) -> Pizza:
        pizza = None
        ingredient_factory = NYPizzaIngredientFactory()

        if item == "cheese":
            pizza = CheesePizza(ingredient_factory)
            pizza.set_name("뉴욕 치즈 피자")
        elif item == "clam":
            pizza = ClamPizza(ingredient_factory)
            pizza.set_name("뉴욕 조개 피자")

        return pizza
