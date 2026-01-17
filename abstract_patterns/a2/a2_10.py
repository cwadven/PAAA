# 이제 피자를 제대로 정의하자.
# pizzas_v2
from abstract_patterns.a2.pizza_stores_v2 import (
    NYPizzaStore,
    ChicagoPizzaStore,
)

ny_store = NYPizzaStore()
chicago_store = ChicagoPizzaStore()

pizza = ny_store.order_pizza("cheese")
print(f"에단이 주문한 {pizza.name}")
print("=" * 20)

pizza = chicago_store.order_pizza("cheese")
print(f"조엘이 주문한 {pizza.name}")