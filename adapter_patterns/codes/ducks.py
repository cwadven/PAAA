from abc import (
    ABC,
    abstractmethod,
)


class Duck(ABC):
    @abstractmethod
    def quack(self):
        raise NotImplementedError

    def fly(self):
        raise NotImplementedError


class MallardDuck(Duck):
    def quack(self):
        print("꽥")

    def fly(self):
        print("날고 있어요!!")
