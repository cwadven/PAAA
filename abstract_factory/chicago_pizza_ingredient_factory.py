from pizza_ingredient_factory_interface import PizzaIngredientFactory


class ChicagoPizzaIngredientFactory(PizzaIngredientFactory):
    def create_dough(self) -> Dough:
        return ThickCrustDough()

    def create_sauce(self) -> Sauce:
        return PlumTomatoSauce()

    def create_cheese(self) -> Cheese:
        return MozzarellaCheese()
        
    def create_veggies(self) -> list[Veggies]:
        return [BlackOlives(), Spinach(), Eggplant()]

    def create_pepperoni(self) -> Pepperoni:
        return SlicedPepperoni()

    def create_clam(self) -> Clam:
        return FrozenClams()
