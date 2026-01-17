import os, time , random
class Unlucky:
    def __init__(s,name:str):
        s.name = name; s.value = 0
    def fancy_print(s,p):
        boxs = ""
        for _ in range(int(s.value / p * 30)): boxs += "■"
        print(f"{s.name} ({s.value}) {boxs}")

#===== SETTINGS ====#
UPDATE_TIME = 0.1 # 음수로 설정시 엔터키로 수동 업데이트
REPEAT = 100

unluckers = [
    Unlucky("이건우"),
    Unlucky("김민주"),
    Unlucky("송호창"),
    Unlucky("이아진"),
    Unlucky("최건희"),
]
#===================#

winning_point = REPEAT // 2 + 1
def clear():
    if os.name == "nt": os.system("cls")
    else: os.system("clear")
for i in range(REPEAT):
    picked = random.choice(unluckers); picked.value += 1
    clear(); print(f"걸린사람 : {picked.name}"); print(f"진행도 : {i + 1} / {REPEAT}")
    for u in unluckers: u.fancy_print(winning_point)
    if UPDATE_TIME < 0: input("Enter 키로 계속...")
    else: time.sleep(UPDATE_TIME)
ordered_loser = sorted(unluckers, key=lambda x: x.value, reverse=True); losers: list[Unlucky] = []
for loser in ordered_loser:
    if ordered_loser[0].value == loser.value: losers.append(loser)

print(" 종료 ! "); time.sleep(1)
final_loser = random.choice(losers)
if len(losers) > 1:
    print(f"동점자 발생!")
    for loser in losers: print(f"{loser.name} : {loser.value}"); time.sleep(0.5)
    print("최종 운없는 사람을 고릅니다... 두구두구"); time.sleep(2)
print(f"최종 걸린사람: {final_loser.name}!!!!!!!!!")
