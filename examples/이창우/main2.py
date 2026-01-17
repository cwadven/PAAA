from abc import abstractmethod, ABC




class FlyBehavior(ABC):
    @abstractmethod
    def fly(self): pass


class FlyNoWay(FlyBehavior):
    def fly(self):
        print("I can't fly.")


class FlyWithWings(FlyBehavior):
    def fly(self):
        print("I'm flying!!")


class FlyWithRocket(FlyBehavior):
    def fly(self):
        print("I'm flying with rocket!!")


class Duck(object):
    def __init__(self, fly_behavior: FlyBehavior):
        self.fly_behavior = fly_behavior
        # 구성 (Composition) 사용

    def quack(self):
        print("Quack, quack!")

    def perform_fly(self):
        self.fly_behavior.fly()

    def set_fly_behavior(self, fb: FlyBehavior):
        self.fly_behavior = fb


class MallardDuck(Duck):
    def __init__(self):
        super().__init__(FlyWithWings())


class RubberDuck(Duck):
    def __init__(self):
        super().__init__(FlyNoWay())


r = RubberDuck()
r.perform_fly()


# naver.com
# 소셜 로그인

# 네이버 로그인
# 구글 로그인
# 페이스북 로그인
# 카카오 로그인
# OAuth 2.0
