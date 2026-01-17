# page. 302
# 친구를 만들지 않고 다른 객체에 영향력 행사하기

# 어떻게 하면 여러 객체와 친구가 되는 것을 피할 수 있을까?
# 4가지 가이드라인이 있다.

# 1. 객체 자체
# 2. 메서드에 매개변수로 전달될 객체
# 3. 메서드를 생성하거나 인스턴스를 만든 객체
# 4. 객체에 속하는 구성 요소. (인스턴스 변수에 의해 참조되는 객쳉를 의미)
# (p7 에 자세한 설명)


# 이 상황에서 "최소 지식 원칙"을 따르려면 객체가 대신 요청하게 해야한다.
# "디미터(데메테르)의 법칙"

# 원칙을 따르지 않는 경우

def get_temp() -> float:
    thermometer: Thermometer = station.get_thermometer()
    return thermometer.get_temperature()


# 원칙을 따르는 경우
def get_temp2() -> float:
    return station.get_temperature()
