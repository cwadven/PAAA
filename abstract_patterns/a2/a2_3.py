from abstract_patterns.a2.pizzas import (
    CheesePizza,
    PepperoniPizza,
    ClamPizza,
    VeggiePizza,
)


# 신매뉴를 팔자
# 그래서 2가지 피자를 메뉴에 추가하기로 했다.
# 이참에 안팔리는 그리스 스타일 피자는 메뉴에서 제거한다.

def order_pizza(pizza_type):
    pizza = None
    # 바뀌는 부분
    # 이 코드는 변경에 닫혀있지 않다.
    # 변경이 되면 코드를 수정해야한다.
    if pizza_type == "cheese":
        pizza = CheesePizza()
    elif pizza_type == "pepperoni":
        pizza = PepperoniPizza()
    elif pizza_type == "clam":
        pizza = ClamPizza()
    elif pizza_type == "veggie":
        pizza = VeggiePizza()

    # 바뀌지 않는 부분
    pizza.prepare()
    pizza.bake()
    pizza.cut()
    pizza.box()
    return pizza

# 문제: 인스턴스를 만드는 구상 클래스를 선택하는 부분
# 상황이 변하면 코드를 변경해야 한다.