from abc import (
    ABC,
    abstractmethod,
)


# [1] 결제 방식 전략 인터페이스
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, machine_name: str):
        raise NotImplementedError


# [2] 구체적인 결제 전략들
class CoinPayment(PaymentStrategy):
    def pay(self, machine_name: str):
        print(f"{machine_name}에 동전을 투입합니다. 💰")


class CardPayment(PaymentStrategy):
    def pay(self, machine_name: str):
        print(f"{machine_name}에 카드를 삽입하고 결제합니다. 💳")


class MobilePayment(PaymentStrategy):
    def pay(self, machine_name: str):
        print(f"{machine_name}에 휴대폰으로 NFC 결제를 진행합니다. 📱")


# [3] 템플릿 메서드 패턴 기반 자판기
class VendingMachine(ABC):
    def __init__(self, name: str, payment_strategy: PaymentStrategy):
        self.name = name
        self.payment_strategy = payment_strategy

    def operate(self):
        """템플릿 메서드: 자판기 동작 흐름"""
        self.insert_money()
        self.select_item()
        self.dispense_item()
        self.print_receipt_or_message()

    def insert_money(self):
        self.payment_strategy.pay(self.name)

    @abstractmethod
    def select_item(self):
        raise NotImplementedError

    @abstractmethod
    def dispense_item(self):
        raise NotImplementedError

    def print_receipt_or_message(self):
        print("🧾 감사합니다. 이용해주셔서 감사합니다.\n")


# [4] 자판기 종류
class CoffeeMachine(VendingMachine):
    def select_item(self):
        print("☕ 커피를 선택했습니다.")

    def dispense_item(self):
        print("☕ 커피를 내보냅니다.")


class DrinkMachine(VendingMachine):
    def select_item(self):
        print("🥤 콜라를 선택했습니다.")

    def dispense_item(self):
        print("🥤 콜라를 내보냅니다.")


class SnackMachine(VendingMachine):
    def select_item(self):
        print("🍪 초코칩 쿠키를 선택했습니다.")

    def dispense_item(self):
        print("🍪 초코칩 쿠키를 내보냅니다.")


# [5] 사용 예시
if __name__ == "__main__":
    # 자판기에 전략 주입
    machines = [
        CoffeeMachine("커피 자판기", CoinPayment()),
        DrinkMachine("음료 자판기", CardPayment()),
        SnackMachine("과자 자판기", MobilePayment()),
    ]

    for machine in machines:
        print(f"--- {machine.__class__.__name__} 동작 ---")
        machine.operate()
