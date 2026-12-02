from fastapi import FastAPI
app = FastAPI()

print("===== 사칙연산 계산기 =====")

while True:
    # 숫자 입력
    num1 = float(input("첫 번째 숫자를 입력하세요: "))
    operator = input("연산자를 입력하세요 (+, -, *, /): ")
    num2 = float(input("두 번째 숫자를 입력하세요: "))

    # 사칙연산
    if operator == "+":
        result = num1 + num2

    elif operator == "-":
        result = num1 - num2

    elif operator == "*":
        result = num1 * num2

    elif operator == "/":
        if num2 == 0:
            print("오류: 0으로 나눌 수 없습니다.")
            continue
        result = num1 / num2

    else:
        print("잘못된 연산자입니다.")
        continue

    # 결과 출력
    print("계산 결과:", result)

    # 계속 계산할지 선택
    answer = input("계속 계산하시겠습니까? (y/n): ")

    if answer.lower() != "y":
        print("계산기를 종료합니다.")
        break
