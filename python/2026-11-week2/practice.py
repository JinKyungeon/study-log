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

# ===== 2일차 (2026-12-04) =====

# %% 2일차 복습: 주문 처리 — 재고 빼고 품절 표시 (안 보고, 키 자리·상품별 if 질문 후 정답)
inventory = {"apple": 3, "banana": 8, "milk": 5}

item_name = input("상품 이름: ")                  # 처음엔 "상품 이름:" 끝 공백 없음 → 상품 이름:apple 처럼 붙음
order_quantity = int(input("주문 수량: "))        # 상품 이름은 글자라 int() 없음, 수량은 int()

# inventory[item_name] = inventory[item_name] - inventory[order_quantity]
#   ← inventory[3] = "3"이라는 키를 찾음 → KeyError: 3. [ ] 안에는 키만, 계산할 값은 밖에서
inventory[item_name] = inventory[item_name] - order_quantity

# 처음엔 apple·banana·milk마다 if/else 3개 → 주문 안 한 상품까지 모두 출력, 상품 100개면 100개
# item_name 하나로 주문한 상품만 바로 찾기 → if/else 하나 (딕셔너리 = 이름표로 바로 찾아감)
if inventory[item_name] == 0:
    print(item_name, "품절")
else:
    print(item_name, "남은 재고", inventory[item_name])   # 문제 형식엔 콜론 없음 (처음엔 "남은 재고:")

print(inventory)
# apple 3  → apple 품절 / {'apple': 0, 'banana': 8, 'milk': 5}
# banana 2 → banana 남은 재고 6 / {'apple': 3, 'banana': 6, 'milk': 5}
# Apple 1  → KeyError: 'Apple' ← 빼는 줄(처음 꺼내는 곳)에서 바로 멈춤

# %% 2일차 타이핑: 딕셔너리를 for로 돌기 — 키가 하나씩 + 합계·필터링 (안 보고 한 번에 정답, 예측도 정답)
inventory = {"apple": 0, "banana": 8, "milk": 0, "bread": 4}
total_stock = 0
sold_out_items = []
for item_name in inventory:                          # 딕셔너리를 돌면 "키"가 하나씩
    print(item_name, inventory[item_name])           # 값은 키로 꺼냄
    total_stock = total_stock + inventory[item_name]     # 합계 패턴 (if 밖 = 전부)
    if inventory[item_name] == 0:
        sold_out_items.append(item_name)             # 필터링 — 숫자 말고 "이름"을 담음

print("총 재고:", total_stock, "품절 상품:", sold_out_items)
# 예측 = 실제:
# apple 0 / banana 8 / milk 0 / bread 4
# 총 재고: 12 품절 상품: ['apple', 'milk']   ← 리스트 출력 작은따옴표 정답! (예측엔 'mlik' 오타만)

# %% 2일차 문제 1: 요일별 접속자 예측 — for 안/뒤 출력 순서, len(딕셔너리) (표 없이 한 번에 정답)
daily_users = {"mon": 120, "tue": 85, "wed": 150, "thu": 95}
busy_days = []
total_users = 0

for day in daily_users:
    user_count = daily_users[day]                    # 값을 한 번 담아 두면 아래가 짧아짐
    total_users = total_users + user_count
    if user_count >= 100:
        busy_days.append(day)                        # if 쪽은 담기만 (출력 없음)
    else:
        print(day, "한산", user_count)

print(busy_days)
print(total_users / len(daily_users))                # len(딕셔너리) = 키 개수 4
# tue 한산 85 / thu 한산 95 / ['mon', 'wed'] / 112.5

# %% 2일차 문제 2: 성적 처리 — 딕셔너리 for + elif + 필터링 + 평균 (로직 한 번에, 출력 이름표 질문 후)
scores = {"minsu": 78, "jiyoung": 92, "hajun": 55, "seoyeon": 64, "doyun": 88}
retest_students = []
total_score = 0

for student_name in scores:
    score = scores[student_name]                     # 처음엔 scores[student_name]을 4번 → 한 번 담기
    if score >= 80:                                  # 큰 기준부터 (>= 60 먼저면 92도 보통)
        print(student_name, "점수", score, "우수")    # 처음엔 점수 없이 "minsu 보통" (문제에 예시 줄이 없었음)
    elif score >= 60:
        print(student_name, "점수", score, "보통")
    else:
        print(student_name, "점수", score, "재시험")
        retest_students.append(student_name)         # else 안 = 재시험만
    total_score = total_score + score                # if 밖 = 모두

print("재시험:", retest_students)                     # 처음엔 이름표 없이 ['hajun']
print("평균:", total_score / len(scores))            # 처음엔 이름표 없이 75.4
# minsu 점수 78 보통 / jiyoung 점수 92 우수 / hajun 점수 55 재시험 / seoyeon 점수 64 보통 / doyun 점수 88 우수
# 재시험: ['hajun'] / 평균: 75.4   (377 / 5)

# %% 2일차 문제 3: 장바구니 결제 — 딕셔너리 두 개, 같은 키로 꺼내기 (한 번에 정답, 이름만 다듬기)
prices = {"apple": 1500, "milk": 2800, "bread": 4500, "egg": 6000}
cart = {"apple": 4, "bread": 2, "egg": 1}
total_amount = 0
for item_name in cart:                               # cart의 키로
    quantity = cart[item_name]
    price = prices[item_name]                        # 같은 키로 prices에서도 꺼냄 (milk는 cart에 없어서 안 나옴)
    item_amount = price * quantity
    # 처음: item_amount = prices[item_name] (가격을 담음), amount = quantity * item_amount
    #   ← 이름이 담긴 값과 어긋남. 가격은 price, 상품별 금액이 item_amount
    print(item_name, quantity, item_amount)
    total_amount = total_amount + item_amount

if total_amount >= 30000:                            # 블록 안에서는 값만 (10월 주문 결제 구조)
    payment_amount = total_amount
else:
    payment_amount = total_amount + 3000

print("총액:", total_amount)
print("결제 금액:", payment_amount)
# egg 1 → apple 4 6000 / bread 2 9000 / egg 1 6000 / 총액: 21000 / 결제 금액: 24000
# egg 3 → egg 3 18000 / 총액: 33000 / 결제 금액: 33000 (예측 정답. 처음 문장 "30000원이 넘지 않아서"는 "넘어서"의 말실수)

# ===== 3일차 (2026-12-06) =====

# %% 3일차 복습: 문구 주문 결제 — 딕셔너리 두 개 (안 보고 한 번에 정답, 이름도 price/item_amount)

prices = {"pen": 1200, "notebook": 3500, "eraser": 800, "file": 2500}
cart = {"pen": 5, "notebook": 4, "file": 2}
total_amount = 0
for item_name in cart:
    price = prices[item_name]
    quantity = cart[item_name]
    item_amount = price * quantity
    
    print(item_name,quantity,item_amount)
    
    total_amount = total_amount + item_amount
if total_amount >= 20000:
    payment_amount = total_amount
else:
    payment_amount = total_amount + 2500

print("총액:",total_amount)
print("결제 금액:", payment_amount)                # 처음엔 "결제금액:" (예시는 띄어쓰기)
# 예측 = 실제: pen 5 6000 / notebook 4 14000 / file 2 5000 / 총액: 25000 / 결제 금액: 25000 (20000 이상 → 배송비 0)

# %% 3일차 타이핑: 함수 def — 만들기·부르기·return (안 보고 한 번에 정답)
def calculate_payment(total_amount):          # ① 만들기 — 이것만으로는 아무 일도 안 일어남
    if total_amount >= 20000:
        shipping_fee = 0                      # 블록 안에서는 값만
    else:
        shipping_fee = 2500
    return total_amount + shipping_fee        # ③ 결과를 부른 곳으로 돌려줌

print(calculate_payment(25000))               # ② 부르기 → total_amount에 25000 → 25000
print(calculate_payment(12000))               # 14500
payment_amount = calculate_payment(18000)     # 돌려받은 값을 변수에 담기
print("결제 금액:", payment_amount)            # 결제 금액: 20500 (예측 정답)

# %% 3일차 문제 1: 쿠폰 예측 — return vs print (3줄 정답, None만 ?로 남김)
def apply_coupon(price):
    return price - 3000                       # 값을 돌려줌 (화면엔 안 나옴)

def show_price(price):
    print("가격", price)                       # 보여 주기만, return 없음

coupon_price = apply_coupon(10000)
shown_price = show_price(10000)               # 가격 10000 ← 함수가 "불릴 때" print 실행
print(coupon_price)                           # 7000
print(shown_price)                            # None ← 예측 ?. return 없는 함수는 None을 돌려줌
print(apply_coupon(apply_coupon(20000)))      # 14000 ← 안쪽부터 17000 → 14000
# shown_price + 1000 → TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
#   'NoneType'이 보이면 return 빠뜨린 함수의 결과를 썼는지 의심

# %% 3일차 문제 2: 등급 함수 — 함수 + 딕셔너리 for (함수는 한 번에, for는 질문 후)
def get_grade(score):
    if score >= 80:
        grade = "우수"                         # 블록 안에서는 글자만 담고
    elif score >= 60:
        grade = "보통"
    else:
        grade = "재시험"
    return grade                              # return은 밖에서 한 번

scores = {"minsu": 78, "jiyoung": 92, "hajun": 55}
# for score in scores:  ← 딕셔너리를 돌면 "키"(이름)가 나옴 → get_grade("minsu")
#   → TypeError: '>=' not supported between instances of 'str' and 'int'
for student_name in scores:                   # 이름이 담긴 값을 말하게
    # print(score, ...)  ← 칸 실행에선 옛 score("hajun")가 남아 "hajun 78 보통"처럼 에러 없이 틀림
    #   Restart 후 NameError: name 'score' is not defined → 결과가 이상하면 Restart
    print(student_name, scores[student_name], get_grade(scores[student_name]))
# minsu 78 보통 / jiyoung 92 우수 / hajun 55 재시험

# %% 3일차 문제 3: 상품 금액 함수 — 매개변수 두 개 (한 번에 정답, 두 번 부르기만 다듬기)
def calculate_item_amount(price, quantity):   # 매개변수 두 개 = 쉼표, 부를 때 넣는 순서대로 담김
    return price * quantity

prices = {"pen": 1200, "notebook": 3500, "file": 2500}
cart = {"pen": 3, "notebook": 2, "file": 4}
total_amount = 0

for item_name in cart:
    # 처음: print 안에서 한 번 + item_amount에 담으며 또 한 번 = 같은 계산 2번
    #   → 계산식을 고칠 때 한 곳만 고치면 출력과 총액이 달라짐. 한 번 구해서 담고 다시 쓰기
    item_amount = calculate_item_amount(prices[item_name], cart[item_name])
    print(item_name, cart[item_name], item_amount)
    total_amount = total_amount + item_amount
print("총액:", total_amount)
# 예측 = 실제: pen 3 3600 / notebook 2 7000 / file 4 10000 / 총액: 20600
# calculate_item_amount(1200) → TypeError: calculate_item_amount() missing 1 required positional argument: 'quantity'
#   (보너스, 예측 안 적음) 매개변수 두 개면 부를 때도 두 개. 에러가 빠진 이름까지 알려 줌

# ===== 4일차 (2026-12-06) — 2주차 마무리 =====

# %% 4일차 복습: 미세먼지 등급 함수 + 딕셔너리 for (안 보고, = / append / return 질문 후 정답)
pm10_by_city = {"seoul": 45, "busan": 82, "daegu": 120, "incheon": 28}
bad_air_cities = []                           # 필터링 시작값 (처음엔 없음)

def get_air_grade(pm10):
    if pm10 >= 81:
        air_grade = "나쁨"                     # 처음엔 등급을 pm10에 다시 담음 → 숫자였다 글자로 바뀌어 헷갈림
    elif pm10 >= 31:                          # 처음엔 30 (조건은 31 이상)
        air_grade = "보통"
    else:
        air_grade = "좋음"                     # 처음엔 "나쁨" 복사 → incheon 28이 나쁨
    return air_grade                          # return 뒤 = 부른 쪽에 돌려줄 "최종 결과"가 담긴 것
    # 처음엔 return 만 → None 돌려줌 → seoul 45 None ...

for city_name in pm10_by_city:                # 키 = 도시 이름 (어제 실수 포인트, 이번엔 정확)
    air_grade = get_air_grade(pm10_by_city[city_name])   # 한 번 담아서 출력·검사에 같이 씀
    print(city_name, pm10_by_city[city_name], air_grade)
    # if air_grade = "나쁨":  ← = 는 담기. 비교는 ==  (스스로 "안 되잖아" 알아챔)
    if air_grade == "나쁨":
        # bad_air_cities[city_name]  ← 꺼내는 모양 + 리스트를 안 만듦
        bad_air_cities.append(city_name)
print("나쁨 도시:", bad_air_cities)
# 예측 = 실제: seoul 45 보통 / busan 82 나쁨 / daegu 120 나쁨 / incheon 28 좋음 / 나쁨 도시: ['busan', 'daegu']

# %% 4일차 문제 1: 월별 매출 평균 예측 — 딕셔너리를 함수에 넣기 (한 번에 정답)
def calculate_average(sales_by_month):        # 딕셔너리 통째로 받음
    total_sales = 0
    for month in sales_by_month:
        total_sales = total_sales + sales_by_month[month]
    return total_sales / len(sales_by_month)  # for 밖 → 다 더한 뒤 한 번만 (for 안이면 첫 바퀴에 바로 끝)

monthly_sales = {"jan": 120, "feb": 80, "mar": 100}
average_sales = calculate_average(monthly_sales)   # sales_by_month = monthly_sales
print(average_sales)                          # 100.0 ← / 결과는 항상 소수점
for month in monthly_sales:
    if monthly_sales[month] > average_sales:
        print(month, "평균 이상")              # jan 평균 이상 (mar 100 > 100.0 은 False)
print(calculate_average({"apr": 10, "may": 20}))   # 15.0 ← 같은 함수, 다른 데이터
# 예측 = 실제: 100.0 / jan 평균 이상 / 15.0

# %% 4일차 문제 2: 발주 필요 상품 찾기 함수 — 리스트를 return (2주차 총정리, 꼬인 3곳 단계 질문 후 정답)
inventory = {"apple": 3, "banana": 12, "milk": 0, "bread": 7}

# 처음 코드: low_items = [] / min_stock = 5 를 함수 밖에, 함수 안에서 low_items.append, return item_name, 부르는 줄 없음
#   → 함수를 안 불러서 [] / 발주 필요: 0 개
#   → return item_name = 마지막 바퀴의 키 "bread" 글자 하나 (목록이 아님)
#   → 리스트가 밖에 있으면 부를 때마다 이어서 쌓임 (5 다음 10 → ['apple', 'milk', 'apple', 'milk', 'bread'])
def find_low_stock_items(inventory, min_stock):
    low_stock_items = []                      # 함수 안 첫 줄 → 부를 때마다 새로 시작
    for item_name in inventory:
        quantity = inventory[item_name]
        if quantity < min_stock:
            low_stock_items.append(item_name)
    return low_stock_items                    # 결과가 담긴 리스트를, for 밖에서 한 번

low_items = find_low_stock_items(inventory, 5)        # 돌려받은 리스트를 담기
print(find_low_stock_items(inventory, 5))             # ['apple', 'milk']
print(find_low_stock_items(inventory, 10))            # ['apple', 'milk', 'bread'] (bread 7 < 10)
print("발주 필요:", len(low_items), "개")              # 발주 필요: 2 개
# 기준 10 예측은 안 적음. 처음엔 10 줄을 5 줄 위에 씀 (예시 순서는 5 → 10)
