from abstract_patterns.a2.pizzas import CheesePizza, PepperoniPizza, ClamPizza, VeggiePizza


# 피자 객체 생성 부분을 전담할 클래스를 정의하면 된다.
# 이 클래스에서 하는 일은 단 하나다.
# 클라이언트가 받을 피자만 만들면 된다.
class SimplePizzaFactory:
    def create_pizza(self, pizza_type):
        if pizza_type == 'cheese':
            return CheesePizza()
        elif pizza_type == 'pepperoni':
            return PepperoniPizza()
        elif pizza_type == 'clam':
            return ClamPizza()
        elif pizza_type == 'veggie':
            return VeggiePizza()

# [질문]
# 이렇게 캡슐화하면 무슨 장점이 있는 건가?
# 아까 문제를 그냥 다른 객체로 넘겨 버렸을 뿐인데??

# [답변]
# SimplePizzaFactory 를 사용하는 클라이언트가 매우 많을 수 있다.
# 여기에는 order_pizza 메서드만 있지만, 피자 객체를 받아서 피자를 설명하거나.
# 가격을 알려 주는 PizzaShopMenu 클래스와 PizzaStore 클래스와는
# 조금 다른 방식으로 피자 주문을 처리하는 HomeDelivery 클래스에도,
# 이 팩토리를 사용할 수 있다.

# 그런 상황에서 피자 객체 생성 작업을 팩토리 클래스로 캡슐화해 놓으면
# 구현을 변경할 때 여기저기 고칠 필요 없이
# 팩토리 클래스 하나만 고치면 된다.

# [질문]
# 팩토리 메서드로 선언한 디자인도 있다. (함수)
# 그 디자인과의 차이?

# [답변]
# 간단한 정적 메서드로 정의하는 방법도 많이 쓴다.
# "정적 팩토리"라고 부리기도 한다.
# 정적 메서드를 쓰면 객체 생성 메서드를 실행하려고 객체의 인스턴스를 만들지 않아도 되기 떄문이다.
# create_pizza() or SimplePizzaFactory.create_pizza()
# 객체를 만들지 않고 함수만 쓰면 사용가능
# 하지만 서브클래스를 만들어서 객체 생성 메서드의 행동을 변경할 수 없다는 단점이 있다.
class Parent:
    def __init__(self):
        print("Parent 생성자")

class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child 생성자")

# Child가 __init__을 재정의했으므로, 생성할 때 다른 행동을 할 수 있습니다.

class Parent:
    @staticmethod
    def create():
        print("Parent 팩토리")
        return Parent()

class Child(Parent):
    @staticmethod
    def create():
        print("Child 팩토리")
        return Child()

p = Parent.create()
# Parent 팩토리

c = Child.create()
# Child 팩토리

# Parent.create()를 호출했을 때, 우리가 기대하는 건 Child 객체 생성으로 바뀌는 것일 수 있어요.
# 하지만 정적 메서드는 클래스 이름에 묶여있기 때문에 오버라이드(재정의)가 안 되고 **숨김(hiding)**만 돼요.

p = Parent.create()
print(type(p))
# <class '__main__.Parent'>

# Parent.create()를 호출하는 한 무조건 Parent 객체만 나옴


# classmethod 로 가능
class Parent:
    @classmethod
    def create(cls):
        print(f"{cls.__name__} 팩토리")
        return cls()

class Child(Parent):
    pass

p = Parent.create()
# Parent 팩토리

c = Child.create()
# Child 팩토리


# 정적 팩토리 메서드는 상속 구조에서 다형성을 지원하지 않기 때문에 서브클래스가 생성 동작을 바꿀 수 없다 → 이게 단점이라는 뜻