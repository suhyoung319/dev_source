# ex02.py '''...''' (이것도 주석)
'''
변수란?
- 데이터를 일시적으로 보관하거나 처리 결과를 담을 수
있는 기억 장소 => 실제 값을 저장하는 메모리 이름
- variable, field, property라고 한다
- 변수에 저장하는 값들을 literal이라고 한다
'''
a=10
#  = : 대입 연산자/할당 연산자
# == : 비교 연산자. 값을 비교함
# a------->{메모리주소값:10}
# a변수에는 메모리 주소값이 할당되고 해당 주소에 10이라는 값이
# 저장되어 있는 형태
print(f"a의 값은 {a}입니다")
print(f"a의 주소값은 {id(a)}입니다")
"""
파이썬 자료형(data type)
[1] 숫자 타입 (Numeric): 정수 int (크기:무제한)/실수 float (8byte)
[2] 문자열 타입 (Character): 문자, 문자열 str (크기: 무제한)
[3] 불린 타입 (Logical): 참(True),거짓(False) bool
"""
b1=123
c=57.89
var1="Python"
d=True
# 1b=456 # [X] 숫자로 시작해선 안된다.(특수문자도 사용불가)
# @@@=789 #[X]

# 각 변수의 값과 타입을 출력하세요
print(b1, type(b1))
print(c, type(c))
print(var1, type(var1))
print(d, type(d))

x=100
print(x, type(x)) #int
x='Bye~'
print(x, type(x)) #str
# 동적 변수: 변수에 대입하는 값에 따라 자료형이 변화한다
a=123
b=345
print(a,b)
a, b= b, a
print(a,b)
x, y, z=1,2,3
print(x, y, z)
# 변수 명명법
'''
- 첫문자는 영문자로 시작. 숫자로 시작 x
- 공백이나 특수문자 사용 안함. 언더바(_)는 사용 가능
- 예약어(keyword) 사용하면 안된다
- 대소문자 구분
- 두 단어 이상 변수로 사용할 때는 camel표기법 helloWorld #중간에 대문자
                            snake표기법 hello_world
'''
s1="오늘도 "
s2="즐거운 하루!!"
s3=365
print(s1+s2) # + : 문자열 결합 연산자
# print(s1+s3) # TypeError발생 +: 문자열끼리만 결합 가능
print(s1+str(s3)) # str(s3) : int형을 str형으로 형변환함
# str(s3) : int형을 str형으로 형변환함
m=100
w,e,r=1,2,3
a=b=c=d=100
print(a,b,c,d)

strVar='1번라인\n2번라인\n3번라인'
print(strVar)
strVar2="""
1. 첫째줄
2. 둘째줄
3. 셋째줄
"""
print(strVar2)

a="홍길동"
b=22
c=66
print(f'이름: {a}\n나이: {b}세\n몸무게: {c}kg')
print(f"""
이름: {a}
나이: {b}세
몸무게: {c}kg
""")

# print() 함수: 출력하는 함수
# input() 함수: 입력받는 함수
age = input('당신의 나이를 입력하세요=>')
print(f'당신은 {age}세 이군요', type(age))
# 10년 뒤 당신은 33세이군요
print(f'10년뒤 당신은 {int(age)+10}세 이군요')
# str을 int형으로 형변환하여 연산함
# 형변환: 정수형=> int() / 실수형 float() / 문자열 str()'''

'''
[1] 이메일과 아이디, 비밀번호를 입력 받고 아래와 같이 출력하세요
Hong 고객님 안녕하세요?
Hong 님의 이메일과 비밀번호는 아래와 같습니다
email: hong@naver.com
ID: hong
password: 123

[2] 국어, 영어, 수학 점수를 입력받고
함계 점수와 평균 점수를 출력하세요
'''
x= input('email을 입력하세요: ')
y= input('ID를 입력하세요: ')
z= input('password를 입력하세요: ')
print(f'email: {x}\nID: {y}\npassword: {z}')


a= input('국어 점수를 입력하세요: ')
b= input('영어 점수를 입력하세요: ')
c= input('수학 점수를 입력하세요: ')
total = float(a) + float(b) + float(c)
avg= total/3
print(f'점수합계: {total}점\n점수평균: {avg}점')