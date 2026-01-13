# ex21_function.py
# 다수값을 반환하는 함수
def add(a,b):
    return a+b # 1개의 값을 반환하는 함수

def calc(a,b):
    tot= a+b
    gop= a*b
    minus= a-b
    divide= a/b
    return tot, gop, minus, divide

result=add(10,20)
print(f'result={result}, type: {type(result)}')

result= calc(10,20)
print(result)
print(type(result))

a,b,c,d= calc(3,1) # unpacking
print(f'{a},{b},{c},{d}')