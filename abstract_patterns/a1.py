from abstract_patterns.ducks import MallardDuck, DecoyDuck, RubberDuck

duck = MallardDuck()

# 오리를 나타내는 클래스는 여러 가지 있지만,
# 컴파일하기 전까지는 어떤 것의 인스턴스를
# 만들어야 하는지 알 수 없음.
_input = input("어디를 갈건가요?")
if _input == "소풍":
    duck = MallardDuck()
elif _input == "사냥":
    duck = DecoyDuck()
elif _input == "목욕":
    duck = RubberDuck()

# 이런 코드를 변경하거나 확장해야 할 때는
# 코드를 다시 확인하고 새로운 코드를 추가하거나
# 기존 코드를 제거해야 한다.
# 따라서 코드를 이런 식으로 만들면
# 관리와 갱신이 어려워지고
# 오류가 생길 가능성도 커진다.

# 하지만 언젠가는 객체를 생성해야 하는데,
# 그때는 어떻게 해야 하나?

# 사실 생성자는 문제가 없다.
# 진짜 말썽을 일으키는 녀석은 바로 "변화"다.
# 변화하는 무언가 때문에 생성자를 조심해서 사용해야한다.


# 인터페이스에 맞춰서 코딩하면
# 시스템에서 일어날 수 있는 여러 변화에 대응 할 수 있다.
# 이유:
# 인터페이스를 바탕으로 만들어진 코드는 어떤 클래스든
# 특정 인터페이스만 구현하면 사용할 수 있기 때문에.
# "다형성"

# 만약 구상 클래스를 많이 사용하면 새로운 구상 클래스가
# 추가될 때마다 코드를 고쳐야 하므로 수많은 문제가
# 생길 수 있다.
class Dog(object):
    def bark(self):
        print("woof!")

_input = input("My Animal")
d = Dog()

class Cat(object):
    def meow(self):
        print("meow!")

_input = input("My Animal")
if _input == "cat":
    c = Cat()
    c.meow()
elif _input == "dog":
    d = Dog()
    d.bark()

# "변경에는 닫혀 있고, 확장에는 열려 있어야 한다."
# 개방-폐쇄 원칙(OCP, Open-Closed Principle)
