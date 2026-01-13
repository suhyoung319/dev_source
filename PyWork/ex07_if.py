# ex07_if.py
# [1] 정수를 하나 입력받아 짝수이면 "Even" 호수 이면 "Odd"를 출력하세요

# [2] 0~9999 사이의 정수를 입력받아 몇자리 수인지 알려주세요
# 15 ==> 2자리수
# 150 == 3자리수

# [3] 정수를 입력하고 입력받은 정수를 3으로 나눈뒤 소수점 첫째 자리에서 반올림하기
# 입력값: 10
# 입력값: 3
# 입력값: 11
# 입력값: 4
print('문제1.')
a = int(input('정수를 하나 입력하세요: '))
if a%2==0:
    print('Even')
else:
    print('Odd')
print('--------------')
print('문제2.')
b = int(input('0~9999사이의 정수를 입력하세요: '))
if b<=9:
    print('1자리수')
elif 9<b<=99:
    print('2자리수')
elif 99<b<=999:
    print('3자리수')
else:
    print('4자리수')
print('--------------')
print('문제3.')
x=int(input('정수를 입력하세요: '))
result=x/3
print('result: ', result)
y=result - int(result)
print('y: ',y)
if y >=0.5:
    result = int(result)+1
else:
    result = int(result)
print(result)