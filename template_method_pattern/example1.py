from abc import (
    ABC,
    abstractmethod,
)


class VendingMachine(ABC):
    def operate(self):
        """템플릿 메서드: 자판기 동작 흐름"""
        self.insert_money()
        self.select_item()
        self.dispense_item()
        self.print_receipt_or_message()

    def insert_money(self):
        print("💰 돈을 투입합니다.")

    @abstractmethod
    def select_item(self):
        raise NotImplementedError

    @abstractmethod
    def dispense_item(self):
        raise NotImplementedError

    def print_receipt_or_message(self):
        print("🧾 감사합니다. 이용해주셔서 감사합니다.\n")


# 커피 자판기
class CoffeeMachine(VendingMachine):
    def select_item(self):
        print("☕ 커피를 선택했습니다.")

    def dispense_item(self):
        print("☕ 커피를 내보냅니다.")


# 음료 자판기
class DrinkMachine(VendingMachine):
    def select_item(self):
        print("🥤 콜라를 선택했습니다.")

    def dispense_item(self):
        print("🥤 콜라를 내보냅니다.")


# 과자 자판기
class SnackMachine(VendingMachine):
    def select_item(self):
        print("🍪 초코칩 쿠키를 선택했습니다.")

    def dispense_item(self):
        print("🍪 초코칩 쿠키를 내보냅니다.")


# 사용 예
if __name__ == "__main__":
    machines = [
        CoffeeMachine(),
        DrinkMachine(),
        SnackMachine(),
    ]

    for machine in machines:
        print(f"--- {machine.__class__.__name__} 동작 ---")
        machine.operate()
