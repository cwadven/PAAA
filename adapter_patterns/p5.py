# page. 280

# 객체 어댑터와 클래스 어댑터

# 앞쪽에 사용했던 어댑터는 객체 어댑터이다.
# 클래스 어댑터 패턴을 쓰려면 다중 상속이 필요한데, 파이썬은 다중 상속을 지원하므로 클래스 어댑터 패턴도 구현할 수 있다.

# 예) 구성(composition 대신 상속)
class Target(object):
    pass


class Adaptee(object):
    pass


class Adapter(Target, Adaptee):
    pass
