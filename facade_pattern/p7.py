class Engine:
    def start(self):
        print("Engine started.")


class Door:
    def lock(self):
        print("Door lock.")


class Key:
    def turns(self):
        print("Key turns.")


class Car:
    def __init__(
            self,
            engine: Engine,
    ):
        self.engine = engine

    def start(self, key: Key):
        # 3번: 직접 생성한 인스턴스
        door = Door()
        # 2번: 매개변수로 전달된 객체의 메서드 호출
        authorized = key.turns()
        if authorized:
            # 4번: 객체의 구성 요소 대상 메서드
            self.engine.start()
            # 1번: 객체 자체의 메서드
            self.update_dashboard_display()
            # 3번: 직접 생성하거나 인스턴스를 만든 객체의 메서드 호출 가능
            door.lock()

    def update_dashboard_display(self):
        print("Car dashboard updated.")
