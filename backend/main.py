from fastapi import FastAPI
app = FastAPI()

# ==================================
# 1. 사칙연산 함수
# ==================================

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "0으로 나눌 수 없습니다."
    return a / b


# ==================================
# 2. 계산기 실행 함수
# ==================================

def calculator():

    print("======================")
    print("     사칙연산 계산기")
    print("======================")

    try:
        num1 = float(input("첫 번째 숫자를 입력하세요: "))

        operator = input("연산자를 입력하세요 (+, -, *, /): ")

        num2 = float(input("두 번째 숫자를 입력하세요: "))

        if operator == "+":
            result = add(num1, num2)

        elif operator == "-":
            result = subtract(num1, num2)

        elif operator == "*":
            result = multiply(num1, num2)

        elif operator == "/":
            result = divide(num1, num2)

        else:
            print("잘못된 연산자입니다.")
            return

        print("----------------------")
        print("계산 결과:", result)
        print("======================")

    except ValueError:
        print("잘못된 입력입니다. 숫자를 입력해주세요.")


# ==================================
# 3. 프로그램 시작
# ==================================

if __name__ == "__main__":
    calculator()
