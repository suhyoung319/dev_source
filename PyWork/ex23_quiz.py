# ex23_quiz.py
'''
[1]
mm 단위 값을 매개변수로 받으면
cm, m, inch로 변환하여 list에 담아 반환하는 함수 구성후 호출
함수명: convertUnit1(mm)
mm 인치 변환 => 0.03937
'''
def convertUnit1(mm):
    cm = mm * 0.1
    m = mm * 0.001
    inch = mm * 0.03937
    return (cm, m, inch)

print("리스트 반환:", convertUnit1(100))

'''
[2]
[1]번 반환값을 tuple로 반환하는 함수도 구성하세요
함수명: convertUnit2(mm)
'''
def convertUnit2(mm):
    cm = mm * 0.1
    m = mm * 0.001
    inch = mm * 0.03937
    return (cm, m, inch)
  
print("튜플 반환:", convertUnit2(100))
'''
[3]
상품명, 정가, 할인율을 매개변수로 받아
해당 상품의 정보를 아래와 같이 출력하는 함수를 구성하세요
함수명: discount(pname, price, rate)
상품명: 배추
정  가: 5,000원
할인율: 20%
할인가: 4,000원
'''
def discount(**kwargs):
    print(kwargs)
discount(상품명="배추", 정가= "5,000원", 할인율="20%", 할인가="4,000원" )
    

'''
[4]
더하기 수행하는 함수: add(a,b)
빼기 수행하는 함수: minus(a,b)
곱하기 수행: multiply(a,b)
나누기 수행: divide(a,b)
위 4개의 함수를 구성하세요
그런뒤 calculation()함수를 구성하고
정수1, 정수2, 연산자(+,-,*,/) 3개 값을 사용자로부터
입력받은 뒤 연산자에 따라 다르게 연산하는 함수를 호출하여 수식과 함께 출력
'''
def calculation(a,b):
    add=a+b
    minus=a-b
    multiply=a*b
    divide=a/b
    return add, minus, multiply, div
    
result