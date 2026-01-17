from abc import (
    ABC,
    abstractmethod,
)


class Turkey(ABC):
    @abstractmethod
    def gobble(self):
        raise NotImplementedError

    def fly(self):
        raise NotImplementedError


class WildTurkey(Turkey):
    def gobble(self):
        print("골골")

    def fly(self):
        print("짧은 거리를 날고 있어요!")
