# 피자 가게가 유명해져서
# 지점을 낼 때가 왔다.
# 각 지점마다 그 지역의 특성과 입맛을 반영한
# 다양한 스타일의 피자
# (뉴욕 스타일, 시카고 스타일, 캘리포니아 스타일 등)
# 을 만들자.
from abstract_patterns.a2.pizza_factories import NYPizzaFactory, ChicagoPizzaFactory
from abstract_patterns.pizza_stores import PizzaStore

# 적당한 팩토리를 사용해도 될 것 같은데
# 하번 사용해보자.

ny_store = PizzaStore(NYPizzaFactory())
ny_store.order_pizza("veggie")

chicago_store = PizzaStore(ChicagoPizzaFactory())
chicago_store.order_pizza("veggie")

# 지점에서 우리가 만든 팩토리로 피자를 만들긴 했는데,
# 굽는 방식이 달라진다거나 종종 피자를 자르는 것을 까먹는 일이 생기기 시작했다.
# 심지어 이상하게 생긴 피자 상자를 쓰는 일도 있었다.

# 이 문제를 해결하려면 PizzaStore 와 피자 제작 코드 전체를 하나로 묶어주는 "프레임워크"를 만들어야한다.

# SimplePizzaFactory 를 만들기 전에 썻던 코드에는 피자를 만드는 코드가
# PizzaStore와 직접 연결되어 있긴 했지만, 유연성이 전혀 없다.
# 어떻게 해야 피자 가게와 피자 만드는 과정을 하나로 묶을 수 있을까?