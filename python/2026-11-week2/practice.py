# 2026년 11월 2주차 연습 — 딕셔너리 { }, 함수 def
# 칸 실행: # %% 위의 Run Cell / 전체 실행: python3 python/2026-11-week2/practice.py

# ===== 1일차 (2026-12-03) =====

# %% 1일차 복습: 회원 나이 나누기 — 리스트 나눠 담기 + 비율 (한 번에 정답)
ages = [23, 17, 35, 14, 41, 19]
adult_ages = []
minor_ages = []

for age in ages:
    if age >= 19:                                  # 19세 "이상" → >=
        adult_ages.append(age)
    else:
        minor_ages.append(age)

adult_ratio = len(adult_ages) / len(ages)          # 비율 = 일부 개수 / 전체 개수
print("성인:", adult_ages)
print("미성년:", minor_ages)
print("성인 비율:", adult_ratio)
# [23, 35, 41, 19] / [17, 14] / 0.6666666666666666

# %% 1일차 타이핑: 딕셔너리 만들기·꺼내기·바꾸기
student = {'이름': '민수', '국어': 85, '수학': 92}

print(student["이름"])
print(student["수학"])

student["국어"] = 90
student["영어"] = 78
print(student)

# %% 1일차 문제 1: 상품 예측 — 꺼내기·바꾸기·KeyError (계산 한 번에, 출력 모양·에러 키 이름 설명 후)
product = {"name": "볼펜", "price": 1500, "stock": 40}
print(product["name"], product["price"])       # 볼펜 1500

product["stock"] = product["stock"] - 15       # 변수 갱신과 같은 모양: 40 - 15
product["price"] = product["price"] * 2        # 1500 * 2
print(product["stock"])                        # 25
print(product)                                 # {'name': '볼펜', 'price': 3000, 'stock': 25}
# 예측 {"name" : "볼펜", ...} ← 값은 맞음. 출력은 항상 작은따옴표 '...', 콜론 뒤에만 한 칸
# print(product["color"])                      # KeyError: 'color'
# 예측 KeyError: 'size' ← 따옴표 안 = 내가 꺼내려던 키 이름 그대로 → 어떤 키가 없는지 알려 줌

# %% 1일차 문제 2: 회원 포인트 적립 — 딕셔너리 값 갱신 + if (한 번에 정답)

member = { "name": "지영", "point" : 1600 , "grade" : "silver"}

purchase_amount = int(input("구매 금액:"))
if purchase_amount >= 30000:
    member["point"] = member["point"] + 500
else:
    member["point"] = member["point"] + 100

if member["point"] >= 2000:                    # 포인트를 먼저 더한 "뒤에" 등급 검사 (순서 반대면 1600 기준으로 검사)
    member["grade"] = "gold"

print(member)
print("등급:", member["grade"])                 # 처음엔 이름표 없이 gold만 → 출력만 보고 무슨 값인지 알 수 있게
# 50000 → 3만 원 이상이라 +500 → 2100 → gold   {'name': '지영', 'point': 2100, 'grade': 'gold'} / 등급: gold
# 10000 → +100 → 1700 → silver 유지              {'name': '지영', 'point': 1700, 'grade': 'silver'} / 등급: silver
# 30000 (경계값) → >= 라서 +500 → gold

# %% 1일차 문제 3: 재고 예측 — 변수를 키로 쓰기 (따옴표 빼고 한 번에 정답)
inventory = {"apple": 10, "banana": 0, "milk": 5}
order = {"item": "apple", "quantity": 4}

item_name = order["item"]                                          # item_name = "apple"
inventory[item_name] = inventory[item_name] - order["quantity"]    # inventory["apple"] = 10 - 4
print(item_name, inventory[item_name])                             # apple 6
# 예측 노트에 inventory[apple] ← 따옴표 없으면 변수 이름 → NameError: name 'apple' is not defined
#   inventory[item_name] (변수 안에 "apple") / inventory["apple"] (글자 그대로) 둘 다 OK

if inventory["banana"] == 0:
    print("banana 품절")                                            # banana 품절

inventory["grape"] = 7                                             # 없던 키 → 추가 (바꾸기와 문법 같음)
inventory["milk"] = inventory["milk"] + inventory["grape"]         # 5 + 7
print(inventory)                                                   # {'apple': 6, 'banana': 0, 'milk': 12, 'grape': 7}
# 예측 {"apple": 6, ...} ← 값·순서 맞음. 출력은 작은따옴표 (문제 1에 이어 두 번째)
# print(inventory["Apple"])                                        # KeyError: 'Apple' ← 대소문자 다르면 다른 키
