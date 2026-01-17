from abstract_patterns.a2.pizza_factories import SimplePizzaFactory


class PizzaStore(object):
    def __init__(self, factory: SimplePizzaFactory):
        self.factory = factory

    def order_pizza(self, size):
        pizza = self.factory.create_pizza(size)
        pizza.prepare()
        pizza.bake()
        pizza.cut()
        pizza.box()
        return pizza

# "간단한 팩토리"
# 디자인 패턴이라기 보다는 프로그래밍에서 자주 쓰이는
# "관용구"에 가깝다.
# 간단한 팩토리를 "팩토리 패턴"이라고 부르는 사람들도 있다.
# 하지만 이건 진짜 정확하게 패턴은 아니다.
# (그렇다고, 이거는 정확한 패턴이 아니에요~ 라고 말해서 민망하게는 하지 말자...)
# (예: 해야됍니다. <-- "속닥" 해야됩니다. 에요~ 같은?)

# 간단한 팩토리가 진짜 패턴이 아니라고 해서 중요하지 않은 건 아니다.
