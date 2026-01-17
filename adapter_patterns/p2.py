from adapter_patterns.codes.ducks import (
    Duck,
    MallardDuck,
)
from adapter_patterns.codes.turkey_adapters import TurkeyAdapter
from adapter_patterns.codes.turkeys import (
    Turkey,
    WildTurkey,
)

def test_duck(_duck: Duck):
    _duck.quack()
    _duck.fly()


# 어댑터 테스트용 코드를 만들어 보자.
duck: Duck = MallardDuck()

turkey: Turkey = WildTurkey()
turkey_adapter: Duck = TurkeyAdapter(turkey)

print("칠면조가 말하길")
turkey.gobble()
turkey.fly()

print("\n오리가 말하길")
test_duck(duck)

print("\n칠면조 어댑터가 말하길")
test_duck(turkey_adapter)



