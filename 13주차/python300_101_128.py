# 101. True와 False의 자료형
print(type(True))  # bool

# 102. 두 수가 같은지 비교
print(3 == 5)  # False

# 103. 크기 비교
print(3 < 5)  # True

# 104. 범위 비교
x = 4
print(1 < x < 5)  # True

# 105. and 연산자
print((3 == 3) and (4 != 3))  # True

# 106. 잘못된 비교 연산자
# print(3 => 4)  # SyntaxError: => 대신 >= 사용

# 107. 조건이 거짓이면 출력하지 않음
if 4 < 3:
    print("Hello World")
# 출력 없음

# 108. 조건이 거짓이면 else 실행
if 4 < 3:
    print("Hello World.")
else:
    print("Hi, there.")
# 출력: Hi, there.

# 109. 조건문과 조건문 밖의 출력
if True:
    print("1")
    print("2")
else:
    print("3")
print("4")
# 출력: 1, 2, 4 (각각 한 줄)

# 110. 중첩 조건문
if True:
    if False:
        print("1")
        print("2")
    else:
        print("3")
else:
    print("4")
print("5")
# 출력: 3, 5 (각각 한 줄)

# 111. 입력한 문자열 두 번 출력
string = input()
print(string * 2)

# 112. 입력한 숫자에 10 더하기
num = int(input("숫자를 입력하세요: "))
print(num + 10)

# 113. 짝수와 홀수 판별
num = int(input())
if num % 2 == 0:
    print("짝수")
else:
    print("홀수")

# 114. 20을 더하고 최댓값을 255로 제한
num = int(input("입력값: ")) + 20
if num > 255:
    num = 255
print("출력값:", num)

# 115. 20을 빼고 결과를 0~255로 제한
num = int(input("입력값: ")) - 20
if num < 0:
    num = 0
elif num > 255:
    num = 255
print("출력값:", num)

# 116. 정각인지 확인
time = input("현재시간:")
if time[-2:] == "00":
    print("정각 입니다.")
else:
    print("정각이 아닙니다")

# 117. 리스트에 과일이 포함되어 있는지 확인
fruit = ["사과", "포도", "홍시"]
name = input("좋아하는 과일은? ")
if name in fruit:
    print("정답입니다.")
else:
    print("오답입니다.")

# 118. 투자 경고 종목 판별 (문제에서 주어진 리스트 사용)
warn_investment_list = ["Microsoft", "Google", "Naver", "Kakao", "SAMSUNG", "LG"]
name = input("종목명: ")
if name in warn_investment_list:
    print("투자 경고 종목입니다.")
else:
    print("투자 경고 종목이 아닙니다.")

# 119. 딕셔너리의 key에 포함되어 있는지 확인
fruit = {"봄": "딸기", "여름": "토마토", "가을": "사과"}
season = input("제가좋아하는계절은: ")
if season in fruit.keys():
    print("정답입니다.")
else:
    print("오답입니다.")

# 120. 딕셔너리의 value에 포함되어 있는지 확인
name = input("좋아하는과일은? ")
if name in fruit.values():
    print("정답입니다.")
else:
    print("오답입니다.")

# 121. 대문자와 소문자 바꾸기
string = input()
if string.islower():
    print(string.upper())
else:
    print(string.lower())

# 122. 점수에 따른 학점 출력 (0~100 입력 가정)
score = int(input("score: "))
if score >= 81:
    grade = "A"
elif score >= 61:
    grade = "B"
elif score >= 41:
    grade = "C"
elif score >= 21:
    grade = "D"
else:
    grade = "E"
print("grade is", grade)

# 123. 외화를 원화로 변환 (문제에서 제시한 환율)
rate = {"달러": 1167, "엔": 1.096, "유로": 1268, "위안": 171}
string = input("입력: ")
num, currency = string.split()
won = float(num) * rate[currency]
print("%.2f 원" % won)

# 124. 세 숫자 중 최댓값 구하기
num1 = int(input("input number1: "))
num2 = int(input("input number2: "))
num3 = int(input("input number3: "))
if num1 >= num2 and num1 >= num3:
    print(num1)
elif num2 >= num3:
    print(num2)
else:
    print(num3)

# 125. 전화번호 앞자리로 통신사 판별 (문제 기준)
number = input("휴대전화 번호 입력: ")
num = number[:3]
if num == "011":
    company = "SKT"
elif num == "016":
    company = "KT"
elif num == "019":
    company = "LGU"
else:
    company = "알수없음"
print(f"당신은 {company} 사용자입니다.")

# 126. 우편번호 앞자리로 구 판별 (문제의 010~019 범위)
num = input("우편번호: ")[:3]
if num in ["010", "011", "012"]:
    print("강북구")
elif num in ["013", "014", "015"]:
    print("도봉구")
else:
    print("노원구")

# 127. 주민등록번호 뒷자리 첫 숫자로 성별 판별 (문제 기준)
# 실습에는 실제 개인정보 대신 가상의 번호를 사용
number = input("주민등록번호: ")
back = number.split("-")[1]
if back[0] == "1" or back[0] == "3":
    print("남자")
else:
    print("여자")

# 128. 지역코드로 서울 출생 여부 판별 (문제의 과거 번호 체계 기준)
number = input("주민등록번호: ")
back = number.split("-")[1]
code = int(back[1:3])
if 0 <= code <= 8:
    print("서울입니다.")
else:
    print("서울이 아닙니다.")
