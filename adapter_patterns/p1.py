# page. 274
from adapter_patterns.codes.ducks import Duck, MallardDuck

# 어댑터 사용 방법 알아보기

# 오리를 생각해봅시다.
# codes/ducks.py

# 이제 새로 등장한 가금류를 봅시다.
# codes/turkeys.py

# page. 275
# Duck 개게가 모자라서 Turkey 객체를 대신 사용해야 하는 상황이라고 가정하자.
# 물론 인터페이스가 다르기에 Turkey 객체를 바로 사용할 수 없다.

ducks: list[Duck] = [
    MallardDuck(),
    MallardDuck(),
    MallardDuck(),
    # Turkey(),  # 사용못함.
]


# 그러기 때문에 어댑터를 만들어보자.
# codes/turkey_adapter.py
