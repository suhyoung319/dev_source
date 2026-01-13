# ex22_lambda.py
# 람다 함수: 한 줄로 쓰는 짧은 익명함수
'''
lambda 매개변수들: 반환값

함수명 = lambda 매개변수: 반환값

- 이름없는 익명함수
- 한 줄로 간단한 계산을 할 때 사용
- 여러 ㅐ개 변수 사용 가능
- return 키워드를 쓰지 않아도 자동으로 반환된다
'''
# 숫자를 매개변수로 넣으면 거듭제곱값을 반환하는 함수
def square(x):
    return x**2
print(square(2))
print(square(8))

sqrt = lambda x: x**2
print(sqrt(4))
print(sqrt(7))

# [1] 매개변수를 1개 받아서 그 값에 10을 더한 값을 반환하는
# 람다함수 구성후 호출
def pls(x):
    return x+10
print(pls(4))
print(pls(7))

pls_2 = lambda x: x+10
print(pls_2(4))
print(pls_2(7))
# [2] 매개변수 2개를 받아 두 수의 더하기값을 반환하는 람다함수
def plx(x,y):
    return x+y
print(plx(4,7))

plx= lambda x,y: x+y
print(plx(4,7))

# [3] 익명함수, 즉시실행함수
print((lambda a: a**3)(2))

# 짝수인지 판별하는 익명함수 구성하고 짝수면 True를 반환하도록 구성후 호출
du= lambda x: x%2==0
print(du(6))
# 문자열을 매개변수에 넣으면 해당 문자열의 길이를 반환하는
# 함수를 람다함수로 구성후 호출. len()함수 활용
string_len = lambda string: len(string)
print(string_len('Python'))
print(string_len("Java"))