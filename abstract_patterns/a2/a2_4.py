from abstract_patterns.a2.pizzas import (
    CheesePizza,
    PepperoniPizza,
    ClamPizza,
    VeggiePizza,
)


# order_pizza 에서 메서드에서 뽑아야 하는 것을 뽑아보자.
# 일단, 객체 생성 코드만 따로 빼서 피자 객체를 만드는 일만 전담하는 객체에 넣어보자.

def order_pizza(pizza_type):
    pizza = None

    # 여기를 빼자~

    # 바뀌지 않는 부분
    pizza.prepare()
    pizza.bake()
    pizza.cut()
    pizza.box()
    return pizza

# 새로 만들 객체를 팩토리라고 부르겠다.
# 객체 생성을 처리하는 클래스를 "팩토리(Factory)"라고 부른다.
# 일단 SimplePizzaFactory 를 만들고 나면 order_pizza 메서드는
# 새로 만든 객체의 클라이언트가 된다.
# 즉, 새로 만든 객체를 호출하는 것이다..
# 피자가 필요할 때마다 피자 공장에 피자 하나 만들어 달라고 부탁한다고 생각하면 된다.
# 이제 더 이상 order_pizza 메서드에서 어떤 피자를 만들지 고민하지 않아도 된다.

# 아직 몇가지 자질구레한 사항을 해결해야 한다.
# 예를 들어 order_pizza 메서드에서 객체를 생성하는 부분에 썻던 코드 대신
# 들어갈 코드를 생각해야한다.
# 일단 간단한 팩토리 클래스를 구현한 후, 어떻게 할지 생각하자.