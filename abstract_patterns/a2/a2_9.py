# class PizzaStore(ABC):
#     def order_pizza(self, pizza_type):
#         # 팩토리 메서드
#         pizza = self.create_pizza(pizza_type)
#         pizza.prepare()
#         pizza.bake()
#         pizza.cut()
#         pizza.box()
#         return pizza
#
#     팩토리 메서드
#     @abstractmethod
#     def create_pizza(self, pizza_type):
#         raise NotImplementedError("서브클래스에서 구현해야 합니다.")
from abstract_patterns.a2.a2_8 import NYPizzaStore

# 피자 만들어보기

# 에단은 NYPizzaStore 에서 합니다.
ny_pizza_store = NYPizzaStore()

# order_pizza 호출
pizza = ny_pizza_store.order_pizza("cheese")

# order_pizza 는 상속 받은 PizzaStore 에서 실행

# class PizzaStore(ABC):
#     def order_pizza(self, pizza_type):
#         # 팩토리 메서드
#         pizza = self.create_pizza(pizza_type)
#         pizza.prepare()
#         pizza.bake()
#         pizza.cut()
#         pizza.box()
#         return pizza

# self.create_pizza(pizza_type) 호출로 NYPizzaStore 의 것 호출

# class NYPizzaStore(PizzaStore):
#     def create_pizza(self, pizza_type):
#         if pizza_type == 'cheese':
#             return NYStyleCheesePizza()
#         elif pizza_type == 'pepperoni':
#             return NYStylePepperoniPizza()
#         elif pizza_type == 'clam':
#             return NYStyleClamPizza()
#         elif pizza_type == 'veggie':
#             return NYStyleVeggiePizza()

# 피자 선택 후,
#         pizza.prepare()
#         pizza.bake()
#         pizza.cut()
#         pizza.box()
# 작업