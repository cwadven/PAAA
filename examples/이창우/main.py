# =========================
# 행동 전략(Strategy) 클래스
# =========================

# --- 날기 전략 ---
class FlyBehavior:

    def fly(self): pass

class AcrobatFly(FlyBehavior):
    def fly(self): print("곡예 비행을 합니다!")

class StraightFly(FlyBehavior):
    def fly(self): print("직선으로 납니다.")

class ShortFly(FlyBehavior):
    def fly(self): print("조금 날다 추락했습니다.")

class NoFly(FlyBehavior):
    def fly(self): print("날 수 없습니다.")


# --- 울음 전략 ---
class CryBehavior:
    def cry(self): pass

class HungryCry(CryBehavior):
    def cry(self): print("삐약삐약")

class AngryCry(CryBehavior):
    def cry(self): print("꽥꽥")

class SickCry(CryBehavior):
    def cry(self): print("낑낑")

class ChickenCry(CryBehavior):
    def cry(self): print("꼬끼오")

class RubberDuckCry(CryBehavior):
    def cry(self): print("꽉꽉")


# --- 달리기 전략 ---
class RunBehavior:
    def run(self): pass

class FastRun(RunBehavior):
    def __init__(self, weight, speed):
        self.weight = weight
        self.speed = speed
    def run(self):
        result = self.weight * self.speed
        print(f"{result} 속력으로 달립니다.")

class NoRun(RunBehavior):
    def run(self):
        print("달리지 않습니다.")


# =========================
# 로그 관리
# =========================
class ActionLogger:
    def log(self, message):
        print(message)
        with open("log.txt", "a") as f:
            f.write(message + "\n")


# =========================
# Bird 클래스
# =========================
class Bird:
    def __init__(self, name, fly_behavior, cry_behavior, run_behavior, logger=None):
        self.name = name
        self.fly_behavior = fly_behavior
        self.cry_behavior = cry_behavior
        self.run_behavior = run_behavior
        self.logger = logger

    def fly(self):
        message = f"{self.name}: "
        print(message, end="")
        self.fly_behavior.fly()
        if self.logger:
            self.logger.log(f"{self.name} flew.")

    def cry(self):
        message = f"{self.name}: "
        print(message, end="")
        self.cry_behavior.cry()
        if self.logger:
            self.logger.log(f"{self.name} cried.")

    def run(self):
        message = f"{self.name}: "
        print(message, end="")
        self.run_behavior.run()
        if self.logger:
            self.logger.log(f"{self.name} ran.")

# =========================
# 새 객체 생성
# =========================
logger = ActionLogger()

앵무새 = Bird(
    "앵무새",
    fly_behavior=AcrobatFly(),
    cry_behavior=HungryCry(),
    run_behavior=FastRun(weight=2, speed=3),
    logger=logger
)

비둘기 = Bird(
    "비둘기",
    fly_behavior=StraightFly(),
    cry_behavior=AngryCry(),
    run_behavior=FastRun(weight=4, speed=3),
    logger=logger
)

닭 = Bird(
    "닭",
    fly_behavior=ShortFly(),
    cry_behavior=ChickenCry(),
    run_behavior=FastRun(weight=4, speed=1),
    logger=logger
)

러버덕 = Bird(
    "러버덕",
    fly_behavior=NoFly(),
    cry_behavior=RubberDuckCry(),
    run_behavior=NoRun(),
    logger=logger
)

# =========================
# 새 이름 → 객체 매핑
# =========================
bird_dict = {
    "앵무새": 앵무새,
    "비둘기": 비둘기,
    "닭": 닭,
    "러버덕": 러버덕
}

# =========================
# 메인 루프
# =========================
def main():
    print("새와 행동을 입력하세요. 예: '앵무새,날기' 종료: '종료'")
    while True:
        select = input("> ")
        if select == "종료":
            break
        try:
            bird_name, action = [s.strip() for s in select.split(",", 1)]
        except ValueError:
            print("','로 새와 행동을 구분하세요.")
            continue

        if bird_name not in bird_dict:
            print("목록에 없는 새입니다.")
            continue

        bird = bird_dict[bird_name]

        if action == "날기":
            bird.fly()
        elif action in ["울기", "소리내기"]:
            bird.cry()
        elif action == "달리기":
            bird.run()
        else:
            print("알 수 없는 행동입니다.")

if __name__ == "__main__":
    main()
